from typing import Any

import unrealsdk
from BouncyLootGod.state import get_globals, game_is_tps, game_is_bl2
from unrealsdk.hooks import Block, Type, prevent_hooking_direct_calls

from mods_base import hook, get_pc
from unrealsdk.unreal import BoundFunction, UObject, WrappedStruct


PLAY_AP_EVENT_ID: int = 1418
PLAY_AP_MENU_NAME: str = "PLAY ARCHIPELAGO"
CONTINUE_AP_EVENT_ID: int = 1419
CONTINUE_AP_MENU_NAME: str = "CONTINUE ARCHIPELAGO"

# This hook is called any time any item is added to the scrolling list menus
# We only turn it on for a limited time while generating the main/pause menus, and use it to inject
# our mods menu instead.
@hook("WillowGame.WillowScrollingList:AddListItem")  # not auto enabled
def add_list_item(
        obj: UObject,
        args: WrappedStruct,
        _3: Any,
        _4: BoundFunction,
) -> type[Block] | None:
    blg = get_globals()
    match args.Caption:
        case "$WillowMenu.WillowScrollingListDataProviderFrontEnd.Play_NewGame" :
            # Add the mod entry right before the New Game option in the menu
            with prevent_hooking_direct_calls():
                enable_ap_play = blg.is_archi_connected and blg.settings.get("character_selected", None)
                obj.AddListItem(PLAY_AP_EVENT_ID, PLAY_AP_MENU_NAME, not enable_ap_play, False)
                obj.AddListItem(CONTINUE_AP_EVENT_ID, CONTINUE_AP_MENU_NAME, not enable_ap_play or not save_is_for_seed(), False)
            return Block
        case "$WillowMenu.WillowScrollingListDataProviderFrontEnd.Play_Continue" :
            return Block
    return None


# These hooks are called to generate the relevant menu entries, we use them to enable and disable
# the per-item hook
@hook("WillowGame.WillowScrollingListDataProviderFrontEnd:Populate")
def frontend_populate_pre(*_: Any) -> None:
    add_list_item.enable()


@hook(
    "WillowGame.WillowScrollingListDataProviderFrontEnd:Populate",
    Type.POST_UNCONDITIONAL,
)
def frontend_populate_post(*_: Any) -> None:
    add_list_item.disable()

if game_is_tps():
    templates = {
        1: "GD_DefaultProfiles.Gladiator.Profile_Gladiator", #Gladiator
        2: "GD_DefaultProfiles.Enforcer.Profile_Enforcer", #Enforcer
        3: "GD_DefaultProfiles.Lawbringer.Profile_Lawbringer", #Lawbringer
        4: "GD_DefaultProfiles.Prototype.Profile_Prototype", #FR4G-TP
        5: "GD_QuincePackageDef.Profiles.Profile_Doppelganger", #Doppelganger
        6: "GD_CrocusPackageDef.Profiles.Profile_Baroness", #Baroness
    }
    char_selection_movies = {
        1: "/ package/UI_CharacterPortraits/Athena", #Gladiator
        2: "/ package/UI_CharacterPortraits/Wilhelm", #Enforcer
        3: "/ package/UI_CharacterPortraits/Nisha", #Lawbringer
        4: "/ package/UI_CharacterPortraits/Fragtrap", #FR4G-TP
        5: "/ package/UI_QU_CharacterPortraits/Jack", #Doppelganger
        6: "/ package/Cro_UI_CharacterPortraits/Aurelia", #Baroness
    }
elif game_is_bl2():
    templates = {
        1: 'GD_DefaultProfiles.Soldier.Profile_Soldier', #axton
        2: 'GD_DefaultProfiles.Assassin.Profile_Assassin', #Zer0
        3: 'GD_DefaultProfiles.Siren.Profile_Siren', #maya
        4: 'GD_DefaultProfiles.Mercenary.Profile_Mercenary', #salvador
        5: 'GD_TulipPackageDef.Profiles.Profile_Mechromancer', #gaige
        6: 'GD_LilacPackageDef.Profiles.Profile_LilacPlayerClass', #krieg
    }
    char_selection_movies = {
        1: "/ package/UI_CharacterPortraits/Soldier", #axton
        2: "/ package/UI_CharacterPortraits/Assassin", #Zer0
        3: "/ package/UI_CharacterPortraits/Siren", #maya
        4: "/ package/UI_CharacterPortraits/Gunzerker", #salvador
        5: "/ package/UI_Tulip_CharacterPortraits/Mechromancer", #gaige
        6: "/ package/UI_LilacCharacterPortraits/Psycho", #krieg
    }
def setup_ap_save(template_name) -> None:
    template_save_game = unrealsdk.find_object('PlayerSaveGame', template_name)
    new_save_game = unrealsdk.construct_object('PlayerSaveGame', template_save_game, template_obj=template_save_game)

    get_pc().GetWillowGlobals().GetWillowSaveGameManager().SetCachedPlayerSaveGame(0, new_save_game)
    get_pc().LoadCachedSaveGame()

def save_is_for_seed() -> bool:
    blg = get_globals()
    seed = blg.settings.get("seed", None)
    if not seed:
        return False
    save_prefix = f"BLG_{seed}"
    return save_prefix in get_pc().GetWillowGlobals().GetWillowSaveGameManager().LastLoadedFilePath

# Called whenever any entry in the menus is clicked. Since we use a custom event, we need a custom
# implementation to actually open it.
@hook("WillowGame.WillowScrollingListDataProviderFrontEnd:HandleClick")
def frontend_handle_click(
        _1: UObject,
        args: WrappedStruct,
        _3: Any,
        _4: BoundFunction,
) -> tuple[type[Block], bool] | None:
    if args.EventID == PLAY_AP_EVENT_ID:
        movie = args.TheList.MyOwnerMovie
        if not movie.IsOverlayMenuOpen():
            char_option = get_globals().settings.get("character_selected", None)
            if char_option:
                setup_ap_save(templates[char_option])
                return _1.HandleClick(int(_1.EVENT_ID_NEW_GAME), args.TheList)
            return Block, True

    if args.EventID == CONTINUE_AP_EVENT_ID:
        movie = args.TheList.MyOwnerMovie
        if not movie.IsOverlayMenuOpen():
            char_option = get_globals().settings.get("character_selected", None)
            if char_option:
                if save_is_for_seed():
                    return _1.HandleClick(int(_1.EVENT_ID_CONTINUE), args.TheList)
                else:
                    return _1.HandleClick(int(_1.EVENT_ID_SELECT_CHARACTER), args.TheList)
            return Block, True

    return None

def refresh_ap_main_menu():
    for scroll_list in unrealsdk.find_all('WillowScrollingList'):
        if str(scroll_list.MyOwnerMovie).startswith("FrontendGFxMovie"):
            scroll_list.Refresh()

@hook("WillowGame.CharacterSelectionReduxGFxMovie:Start", Type.POST)
def select_character_start(
        mov: UObject,
        _1: WrappedStruct,
        _3: Any,
        _4: BoundFunction):
    blg = get_globals()
    if not blg.is_archi_connected:
        return
    char_selection = blg.settings.get("character_selected", None)
    if not char_selection:
        return
    chars = [char for char in mov.SelectableCharacters if char.GetPortraitSwfMoviePath() == char_selection_movies[char_selection]]
    mov.SelectableCharacters = chars
    if len(chars) == 1:
        mov.SetSelectedCharacterIndex(0, 0)
    
@hook("WillowGame.WillowSaveGameManager:SaveGame")
def save_game_ap(mgr: UObject, args, ret: Any, func: BoundFunction):
    blg = get_globals()
    seed = blg.settings.get("seed", None)
    save_prefix = f"BLG_{seed}"
    if blg.is_archi_connected and seed and not args.FileName.startswith(save_prefix):
        return Block, mgr.SaveGame(args.ControllerId, args.SaveGame, f"{save_prefix}{args.FileName}", args.PS3UserNum)
    return None
@hook("WillowGame.WillowSaveGameManager:BeginLoadGame")
def begin_load_game_ap(mgr: UObject, args, ret: Any, func: BoundFunction):
    blg = get_globals()
    seed = blg.settings.get("seed", None)
    save_prefix = f"BLG_{seed}"
    if blg.is_archi_connected and seed and not args.FileName.startswith(save_prefix):
        return Block, mgr.BeginLoadGame(args.ControllerId, f"{save_prefix}{args.FileName}", args.PS3UserNum)
    return None
@hook("WillowGame.WillowSaveGameManager:GetSaveGameList")
def get_save_game_ap(mgr: UObject, args, ret: Any, func: BoundFunction):
    blg = get_globals()
    seed = blg.settings.get("seed", None)
    save_prefix = f"BLG_{seed}"
    if blg.is_archi_connected and seed and not args.SaveFilePrefix.startswith(save_prefix):
        return Block, mgr.GetSaveGameList(args.ControllerId, args.PS3UserNum, f"{save_prefix}{args.SaveFilePrefix}", args.PS3UserNum)
    return None
@hook("WillowGame.LoadCharacterLobbyGFxObject:SetCharacterInfo")
def set_save_game_ap_char_info(mgr: UObject, args, ret: Any, func: BoundFunction):
    blg = get_globals()
    with prevent_hooking_direct_calls():
        args.CharPlaythrough += f"   <font color='#BB2222' size='12'>AP - {blg.settings.get("seed")}</font>" 
        return Block, func(args)
@hook("WillowGame.CharacterSelectionGFxObject:AddSelectableCharacter")
def add_select_character(
        _1: UObject,
        args: WrappedStruct,
        _3: Any,
        _4: BoundFunction):
    char_selection = get_globals().settings.get("character_selected", None)
    if not char_selection:
        return True
    char_icon_movie = char_selection_movies.get(char_selection, None)
    if args.IconMoviePath != char_icon_movie:
        return Block
    return None
main_menu_hooks = [
    add_select_character,
    save_game_ap,
    get_save_game_ap,
    set_save_game_ap_char_info,
    select_character_start,
    frontend_populate_pre,
    frontend_handle_click,
    frontend_populate_post,
    begin_load_game_ap
]
