import typing
from dataclasses import dataclass
from Options import Choice, Option, DeathLink, Range, Toggle, OptionSet, OptionList, PerGameCommonOptions, StartInventoryPool, FreeText
from .Locations import location_name_to_id

# goal
class Goal(Choice):
    """The victory condition for your run. Set to "custom" to use the Custom Goal option.
    Rough (extremely rough) Estimates for pre-set goals (highly variable based on luck and other options):
    save_roland (W4R-D3N): 3 hours
    face_mcshooty: 6 hours
    saturn: 7 hours
    warrior: 8 hours
    terramorphous: 10 hours
    """
    display_name = "Goal"
    option_custom = 0
    option_save_roland = 1
    alias_roland = 1
    alias_warden = 1
    alias_w4rd3n = 1
    option_face_mcshooty = 2
    option_saturn = 3
    option_warrior = 4
    option_terramorphous = 5
    alias_terra = 5
    default = 4

# custom_goal
class CustomGoal(OptionSet):
    """As an advanced option, specify the victory condition as any reachable location (can be multiple locations).
    This option does nothing unless goal is set to "custom".
    If you specify multiple values, you win once you complete all of them.
    Please specify valid locations which can be found in archi_defs or archi_data.
    ex. ["Enemy: W4R-D3N", "Enemy: Hyperius", "Chest LeviathansLair: Lost Lost Treasure"]
    """
    display_name = "Custom Goal"
    valid_keys = list(location_name_to_id.keys())
    default = []

# delete_starting_gear
class DeleteStartingGear(Choice):
    """Deletes your character's gear on first connection, avoids granting checks immediately for Skyrocket, Gearbox guns, etc.
    (Please be careful to back up your saves and load the correct character)"""
    display_name = "Delete Starting Gear"
    option_keep = 0
    alias_off = 0
    alias_false = 0
    option_delete = 1
    alias_remove = 1
    alias_remove_all = 1
    alias_on = 1
    alias_true = 1
    default = 0

# gear_licenses
class GearLicenses(Choice):
    """Gear Licenses will be added to the item pool as receivable items. (Ex. Uncommon Pistol)
    You will need to receive the license before being able to equip that kind of gear + rarity combo.
    disabled = Exclude from Item Pool, ability to equip things is always unlocked.
    exclude_seraph_plus = Seraph, Pearlescent, and Effervescent are excluded
    exclude_pearl_plus = Pearlescent and Effervescent are excluded
    exclude_rainbow = Effervescent is excluded
    all = All licenses are added to the pool
    """
    display_name = "Gear Rarity Receivable Items"
    option_disabled = 0
    alias_remove = 0
    alias_remove_all = 0
    alias_off = 0
    alias_false = 0
    alias_none = 0
    option_exclude_seraph_plus = 1
    option_exclude_pearl_plus = 2
    option_exclude_rainbow = 3
    option_all = 4
    alias_on = 4
    alias_true = 4
    alias_keep = 4
    default = 1

# receive_gear
class ReceiveGearItems(Choice):
    """When receiving gear licenses from the item pool, does it spawn for you or do you only get the ability to equip the ones you find.
    This option does nothing if gear_licenses is disabled
    equip_only = do not spawn gear when receiving a license
    receive = spawn gear when receiving a license
    """
    display_name = "Gear Receive Type"
    option_equip_only = 0
    alias_off = 0
    alias_none = 0
    alias_false = 0
    alias_equip = 0
    alias_dont_receive = 0
    option_receive = 1
    alias_do_receive = 1
    alias_receive_all = 1
    alias_on = 1
    alias_true = 1
    default = 1

# filler_gear
class FillerGear(Choice):
    """What kind of filler gear should be added to the item pool? This option is ignored if "gear" does not appear in filler_item_rotation.
    unique = Unique items (Legendaries, Seraphs, etc. but as filler)
    rarity_groups = Common, Uncommon, etc. as filler
    both = Both unique and non-unique gear
    """
    display_name = "Filler Gear"
    option_unique = 1
    option_rarity_groups = 2
    option_both = 3
    option_unique = 1
    option_rarity_groups = 2
    option_both = 3
    alias_on = 3
    alias_true = 3
    alias_keep = 3
    default = 1

# filler_item_rotation
class FillerItemRotation(OptionList):
    """What items should be added to fill out the rest of the filler item pool.
    Filler items will be added to the item pool in a round-robin fashion, so any item in this list will be added many times.
    Include more instances of an item type by including it multiple times. Items will be added in the same ratio as they appear in this list.
    You can find item names in archi_data.py. Examples of items to use: 
    "RandomCandy", "YellowCandy", "3 Skill Points", "$100", "10 Eridium", "10% Exp", "Filler Gear: Gemstone Pistol", "Filler Gear: Unkempt Harold", "Trap Spawn: Saturn"
    You can also include "gear" and "sdu"
    "gear" will cycle through gear based on the choice in filler_gear.
    "sdu" will cycle through backpack and ammo upgrades up to the vanilla max levels.
    "3 Skill Points" is handled specially and will stop being added once you can reach 120 skill points.
    Note: 1 instance of every filler item aside from "Filler Gear" is included regardless of what you put in this list, and "3 Skill Points" is automatically included enough times to reach 27 skill points.
    Quest rewards are added separately from this rotation list (see quest_reward_items)
    Trap spawns are added separately from this rotation list (see spawn_traps), but you can add more here if you're crazy.
    """
    display_name = "Filler Item Rotation"
    from .archi_defs import item_data_table
    valid_keys = [k for k, v in item_data_table.items() if v.item_kind in ("filler", "trap")] + ["gear", "sdu"]
    default = ["RandomCandy", "gear", "sdu", "3 Skill Points", "$100", "10 Eridium", "10% Exp"]

# level_up_checks
class LevelUpChecks(Choice):
    """Adds checks into the location pool for leveling up (level 2 through 30)
    Level Ups are removed/skipped when using "Override Level 15" or "Override Level 30"
    """
    display_name = "Level Up Checks"
    option_none = 0
    alias_remove = 0
    alias_remove_all = 0
    alias_off = 0
    alias_false = 0
    option_all = 1
    alias_keep = 1
    alias_on = 1
    alias_true = 1
    default = 1

# named_enemy_checks
class NamedEnemyChecks(Choice):
    """Adds checks into the location pool for killing named enemies
    """
    display_name = "Named Enemy Checks"
    option_none = 0
    alias_remove = 0
    alias_remove_all = 0
    alias_off = 0
    alias_false = 0
    option_all = 1
    alias_keep = 1
    alias_on = 1
    alias_true = 1
    # TODO: add setting for optional enemies only
    default = 1

# vault_symbols
class VaultSymbols(Choice):
    """Vault Symbols as location checks
    none = No vault symbols are checks. Cult of the Vault challenges are also removed.
    all = All vault symbols are checks. Cult of the Vault challenges are handled by "challenge_checks".
    remove_symbols = Individual vault symbols are removed as checks. Cult of the Vault challenges are handled by "challenge_checks".
    """
    display_name = "Vault Symbols"
    option_none = 0
    alias_remove = 0
    alias_remove_all = 0
    alias_off = 0
    alias_false = 0
    option_all = 1
    alias_keep = 1
    alias_on = 1
    alias_true = 1
    option_remove_symbols = 2
    alias_symbols_remove = 2
    alias_remove_individual = 2
    default = 1

# vending_machines
class VendingMachines(Choice):
    """Vending Machines as location checks"""
    display_name = "Vending Machines"
    option_none = 0
    alias_remove = 0
    alias_remove_all = 0
    alias_off = 0
    alias_false = 0
    option_all = 1
    alias_keep = 1
    alias_on = 1
    alias_true = 1
    default = 1

# entrance_locks
class EntranceLocks(Choice):
    """
    Moving to another map area (regular or fast travel) is disabled until the associated item is found
    Turning this option off has strange implications. You will basically be expected to goal in sphere one, since nothing would be "out of logic" for you.
    all = You are required to unlock travel items in order to travel to other map areas
    no_locks = Travel Items are not included in the multiworld.
    """
    display_name = "Entrance Locks"
    option_no_locks = 0
    alias_none = 0
    alias_remove = 0
    alias_remove_all = 0
    alias_off = 0
    alias_false = 0
    option_all = 1
    alias_keep = 1
    alias_on = 1
    alias_true = 1
    default = 1

# fully_unlocked_mode
class FullyUnlockedMode(Choice):
    """
    Connect all regions directly to the Menu region instead of connecting them to each other, and remove story quests from the location pool.
    You will be sent through the game's areas in a random order.
    Your character will have the story quests marked complete, and all side quests and map objectives will be available to you as soon as you can enter that area.
    """
    display_name = "Fully Unlocked Mode"
    option_off = 0
    alias_none = 0
    alias_disabled = 0
    alias_remove = 0
    alias_remove_all = 0
    alias_false = 0
    option_on = 1
    alias_enabled = 1
    alias_all = 1
    alias_true = 1
    # option_side_quests_only
    # alias_side_quests
    # alias_side_quest
    # alias_sidequests_only
    # alias_sidequests
    # alias_sidequest

    default = 0

# progressive_travel_groups
class ProgressiveTravelGroups(OptionSet):
    """
    Unlock regions progressively instead of individually. Choose which progressive groups should be included.
    Other regions will be unlocked individually if they are not removed from generation.
    full list of options: ["basegame", "basegame_side", "ffs", "tina", "torgue", "scarlett", "hammerlock", "headhunter"]
    """
    display_name = "Progressive Travel Groups"
    valid_keys = ["basegame", "basegame_side", "ffs", "tina", "torgue", "scarlett", "hammerlock", "headhunter"]
    default = []

# backpack_pool
class BackpackPool(Choice):
    """
    Backpack upgrades are added to the sdu pool. Include "sdu" or "Backpack Upgrade" in the filler item rotation to make them appear in the world.
    vanilla = up to 9 progressive backpack upgrades are added to the pool.
    vanilla_plus = up to 10 progressive backpack upgrades are added to the pool. Obtaining the 10th unlocks an infinite backpack.
    infinite_only = backpack upgrades are removed from the filler item pool. One infinite backpack upgrade is added to the item pool.
    infinite_always = backpack upgrades are removed from the filler item pool. Start the game with infinite backpack unlocked.
    """
    display_name = "Backpack Pool"
    option_vanilla = 0
    alias_normal = 0
    option_vanilla_plus = 1
    option_infinite_only = 2
    option_infinite_always = 3
    alias_infinite = 3
    default = 0

# jump_checks TODO: technically not "checks", but alternate wording sounds clunky
class JumpChecks(Choice):
    """How many jump checks should be added to the pool. You will not start with the ability to jump unless you add "Progressive Jump" to your start_inventory_from_pool"""
    display_name = "Jump Checks"
    option_not_disabled = 0
    option_1 = 1
    option_2 = 2
    option_3 = 3
    option_4 = 4
    option_5 = 5
    default = 3

# max_jump_height
class MaxJumpHeight(Choice):
    """Each jump check will give you an equivalent fraction of your max jump height.
    If Jump Checks is set to "not disabled" you will simply jump this high.
    high = 1.5x
    extra high = 2x"""
    display_name = "Max Jump Height"
    option_regular = 0
    option_high = 1
    option_extra_high = 2
    default = 0

# sprint_checks TODO: technically not "checks", but alternate wording sounds clunky
class SprintChecks(Choice):
    """How many sprint checks should be added to the pool. You will not start with the ability to sprint unless you add "Progressive Sprint" to your start_inventory_from_pool"""
    display_name = "Sprint Checks"
    option_not_disabled = 0
    option_1 = 1
    option_2 = 2
    option_3 = 3
    option_4 = 4
    option_5 = 5
    default = 3

# max_sprint_speed
class MaxSprintSpeed(Choice):
    """Each sprint check will give you an equivalent fraction of your max sprint speed.
    If Sprint Checks is set to "not disabled" you will simply sprint this fast.
    fast = 1.5x
    extra fast = 2x"""
    display_name = "Max Sprint Speed"
    option_regular = 0
    option_fast = 1
    option_extra_fast = 2
    option_supersonic = 4
    default = 0

# spawn_traps
class SpawnTraps(Choice):
    """Add Spawn Traps to the item pool. Digistruct Peak DLC is required for these to work!
    You can include more instances of them by setting this option to a number, up to 10."""
    display_name = "Spawn Traps"
    option_0 = 0
    alias_none = 0
    alias_remove = 0
    alias_remove_all = 0
    alias_off = 0
    alias_false = 0
    option_1 = 1
    alias_all = 1
    alias_keep = 1
    alias_on = 1
    alias_true = 1
    option_2 = 2
    option_3 = 3
    option_4 = 4
    option_5 = 5
    option_6 = 6
    option_7 = 7
    option_8 = 8
    option_9 = 9
    option_10 = 10
    default = 1

# quest_completion_checks
class QuestCompletionChecks(Choice):
    """Quests completions count as location checks
    none = turn this option off
    all = include all quests in valid regions in the location pool
    story_only = includes quests but keeps story quests only, removing side quests
    sidequest_only = includes quests but keeps side quests only, removing story quests
    """
    display_name = "Quest Completion Checks"
    option_none = 0
    alias_remove = 0
    alias_remove_all = 0
    alias_off = 0
    alias_false = 0
    option_all = 1
    alias_keep = 1
    alias_on = 1
    alias_true = 1
    option_story_only = 2
    alias_story = 2
    option_sidequest_only = 3
    alias_sidequest = 3
    default = 1

# quest_reward_items
class QuestRewardItems(Choice):
    """Quest rewards are not given at time of quest completion and are instead added to the item pool
    none = turn this option off
    all = include all quest rewards in the item pool
    only_gear = include quest rewards in the item pool but remove rewards that do not include gear (ex. Best Minion Ever only grants money)
    only_included_regions = include quest rewards in the item pool but remove quests associated with excluded regions (like DLC that has been turned off; use this if there is DLC you don't own)
    only_included_regions_gear = combination of only_included_regions and only_gear
    """
    display_name = "Quest Reward Items"
    option_none = 0
    alias_remove = 0
    alias_remove_all = 0
    alias_off = 0
    alias_false = 0
    option_all = 1
    alias_keep = 1
    alias_on = 1
    alias_true = 1
    option_only_gear = 2
    option_only_included_regions = 3
    option_only_included_regions_gear = 4
    default = 4

# generic_mob_checks
class GenericMobChecks(Choice):
    """Adds checks into the location pool for farming generic mobs. They will drop a for you to pick up. Select a drop chance from 1-10% (default 5%)"""
    display_name = "Generic Mob Checks"
    option_disabled = 0
    alias_off = 0
    alias_none = 0
    alias_false = 0
    alias_remove = 0
    alias_remove_all = 0
    option_1_percent = 1
    option_2_percent = 2
    option_3_percent = 3
    option_4_percent = 4
    option_5_percent = 5
    alias_on = 5
    alias_true = 5
    option_6_percent = 6
    option_7_percent = 7
    option_8_percent = 8
    option_9_percent = 9
    option_10_percent = 10
    default = 5


# gear_rarity_checks
class GearRarityChecks(Choice):
    """Adds checks into the location pool for the first time you pick up gear of each type + rarity combination
    exclude_seraph_plus = Seraph, Pearlescent, and Effervescent are excluded
    exclude_pearl_plus = Pearlescent and Effervescent are excluded
    exclude_rainbow = Effervescent is excluded
    """
    display_name = "Gear Rarity Checks"
    option_disabled = 0
    alias_remove = 0
    alias_remove_all = 0
    alias_off = 0
    alias_false = 0
    alias_none = 0
    option_exclude_seraph_plus = 1
    option_exclude_pearl_plus = 2
    option_exclude_rainbow = 3
    option_all = 4
    alias_keep = 4
    alias_on = 4
    alias_true = 4
    default = 1

# challenge_checks
class ChallengeChecks(Choice):
    """Adds checks into the location pool for completing BAR challenges
    none = No challenge checks in the location pool
    all = Completing level 1 of all challenge checks will be included in the location pool
    region_based_only = Only include the BAR challenges that are for completing region-specific tasks (ex. Cult of the Vault, Collect Echos)
    general_only = Only include the BAR challenges that are for general tasks (ex. Get Second Winds, Deal Shock Damage)
    """
    display_name = "BAR Challenge Checks"
    option_none = 0
    alias_remove = 0
    alias_remove_all = 0
    alias_off = 0
    alias_false = 0

    option_all = 1
    alias_level_1 = 1
    alias_keep = 1
    alias_on = 1
    alias_true = 1

    option_region_based_only = 2
    alias_region_based = 2
    alias_reg_based = 2

    option_general_only = 3
    alias_general = 3

    default = 1

# chest_checks
class ChestChecks(Choice):
    """
    Adds checks for opening most Red Chests
    """
    display_name = "Red Chest Checks"
    option_none = 0
    alias_remove = 0
    alias_remove_all = 0
    alias_off = 0
    alias_false = 0
    option_all = 1
    alias_keep = 1
    alias_on = 1
    alias_true = 1
    default = 1

# class ControlTraps(Choice):
#     """Add Control Traps to the item pool"""
#     display_name = "Entrance Locks"
#     option_none = 0
#     option_all = 1
#     default = 0


# class FillExtraChecksWith(Choice):
#     """
#     Fill extra checks with this kind of item
#     """
#     display_name = "Fill Extra Checks With"
#     option_legendary_guns_and_items = 0
#     option_legendary_items = 1
#     option_legendary_guns = 2
#     option_purple_rarity_stuff = 3
#     default = 0

# TODO: remove_x_checks should maybe be renamed to x_checks: remove/none/off and keep/all/on

# remove_missable_checks
class RemoveMissableChecks(Choice):
    """
    Removes checks that are easy to miss if you don't know they're there, such as timed challenges, hidden non-respawnable enemies, etc.
    Ex. Challenge EridiumBlight: Save the Turrets, Enemy: The Rat in the Hat
    keep = don't remove any checks
    remove = remove missable checks
    """
    display_name = "Remove Missable Checks"
    option_keep = 0
    option_remove = 1
    alias_remove_all = 1
    default = 1

# remove_coop_checks
class RemoveCoopChecks(Choice):
    """
    Removes checks that are impossible or difficult to do while playing solo
    keep = don't remove any checks
    remove_impossible = only remove impossible checks
    remove_all = remove difficult and impossible checks
    """
    display_name = "Remove Co-op Checks"
    option_keep = 0
    option_remove_impossible = 1
    option_remove_all = 2
    alias_remove = 2
    default = 2

# remove_ffs_checks
class RemoveFFSChecks(Choice):
    """
    Removes checks and quest rewards associated with Fight for Sanctuary DLC
    """
    display_name = "Remove Fight for Sanctuary DLC Checks"
    option_keep = 0
    option_remove = 1
    alias_remove_all = 1
    default = 0

# remove_tina_checks
class RemoveTinaChecks(Choice):
    """
    Removes checks and quest rewards associated with Tiny Tina's Assault on Dragon Keep DLC
    """
    display_name = "Remove Tiny Tina DLC Checks"
    option_keep = 0
    option_remove = 1
    alias_remove_all = 1
    default = 0

# remove_torgue_checks
class RemoveTorgueChecks(Choice):
    """
    Removes checks associated with Mr. Torgue's Campaign of Carnage DLC
    """
    display_name = "Remove Torgue DLC Checks"
    option_keep = 0
    option_remove = 1
    alias_remove_all = 1
    default = 0

# remove_scarlett_checks
class RemoveScarlettChecks(Choice):
    """
    Removes checks associated with Sir Hammerlock's Big Game Hunt (Oasis) DLC
    """
    display_name = "Remove Scarlett DLC Checks"
    option_keep = 0
    option_remove = 1
    alias_remove_all = 1
    default = 0

# remove_hammerlock_checks
class RemoveHammerlockChecks(Choice):
    """
    Removes checks associated with Sir Hammerlock's Big Game Hunt (Hunter's Grotto) DLC
    """
    display_name = "Remove Hammerlock DLC Checks"
    option_keep = 0
    option_remove = 1
    alias_remove_all = 1
    default = 0

# remove_digi_peak_checks
class RemoveDigiPeakChecks(Choice):
    """
    Removes checks associated with Digistruct Peak DLC
    """
    display_name = "Remove Digistruct Peak Checks"
    option_keep = 0
    option_remove = 1
    alias_remove_all = 1
    default = 0

# remove_headhunter_checks
class RemoveHeadhunterChecks(Choice):
    """
    Removes checks associated with Hallowed Hollow, Gluttony Gulch, Marcus's Mercenary Shop, Rotgut Distillery and Wam Bam Island
    """
    display_name = "Remove Headhunter Checks"
    option_keep = 0
    option_remove = 1
    alias_remove_all = 1
    default = 0

# remove_base_game_checks
class RemoveBaseGameChecks(Choice):
    """
    Removes checks associated with regions in the base game
    """
    display_name = "Remove Base Game Checks"
    option_keep = 0
    option_remove = 1
    alias_remove_all = 1
    default = 0

# remove_specific_region_checks
# TODO: rename. maybe to remove_specific_regions
# TODO: where's a better place to find the region names?
class RemoveSpecificRegionChecks(OptionSet):
    """
    Select specific regions to remove from the randomization. Find region names in Regions.py
    You might still be expected to enter the specified region (especially if it's required for the story), but checks associated with the region will not be included in the world.
    More checks than expected might be removed due to the way dependencies are set up. Use include_locations to keep specific checks that you don't want removed.
    ex. remove_specific_region_checks: ["FinksSlaughterhouse", "TerramorphousPeak"]
    """
    display_name = "Remove Specific Regions"
    from .Regions import region_data_table
    valid_keys = list(region_data_table.keys())

# remove_locations
class RemoveLocations(OptionSet):
    """
    Select specific locations to remove from the randomization. Find location names in archi_data.py
    Differs from exclude_locations in that it actually removes the location, reducing the number of locations for hint cost and not causing issues with accessibility check.
    If you get accessibility warnings about certain locations, you may want to place those here.
    ex. remove_locations: ["Enemy: BNK-3R", "Challenge CausticCaverns: Ever Blow Bubbles...?"]
    """
    display_name = "Remove Locations"
    valid_keys = list(location_name_to_id.keys())

# include_locations
class IncludeLocations(OptionSet):
    """
    Select specific locations to force them to be included in the generation, even if they are removed by other rules. Find location names in archi_data.py
    ex. include_locations: ["Symbol WindshearWaste: Claptrap's Closet", "Challenge Loot: Open Pandora's Boxes"]
    """
    display_name = "Include Locations"
    valid_keys = list(location_name_to_id.keys())

# remove_raidboss_checks
class RemoveRaidbossChecks(Choice):
    """
    Removes checks associated with raid bosses
    """
    display_name = "Remove Raid Boss Checks"
    option_keep = 0
    option_remove = 1
    alias_remove_all = 1
    # maybe options for specific ones in the future.
    default = 0


# character_selected
class Character(Choice):
    """
    Select which character to play as, blocks out other characters from selection
    """
    display_name = "Playable Character"
    option_all = 0
    alias_ingame_select = 0
    option_axton = 1
    alias_commando = 1
    option_zer0 = 2
    alias_zero = 2
    alias_assassin = 2
    option_maya = 3
    alias_siren = 3
    option_salvador = 4
    alias_gunzerker = 4
    option_gaige = 5
    alias_mechromancer = 5
    option_krieg = 6
    alias_psycho = 6
    default = 0
    
# always_on_level
class AlwaysOnLevel(Choice):
    """
    Make enemies always on level, providing a UVHM-like experience.
    With this option on, generation logic may expect a strange path through the game.
    disabled = Enemies will be kept at vanilla levels.
    enabled = All enemies will be set to your level.
    down_only = Higher level enemies will be lowered to your level.
    up_only = Lower level enemies will be brought up to your level. (logic unchanged)
    """
    display_name = "Always On Level"
    option_disabled = 0
    alias_disable = 0
    alias_off = 0
    alias_false = 0
    alias_vanilla = 0
    option_enabled = 1
    alias_enable = 1
    alias_on = 1
    alias_all = 1
    alias_true = 1
    option_down_only = 2
    alias_down = 2
    option_up_only = 3
    alias_up = 3
    default = 0


# max_level_checks
class MaxLevelChecks(Choice):
    """
    Removes checks associated with higher levels, like enemies and areas beyond your intended end point.
    Don't select an arbitrary number, options are listed below.
    none = don't remove any checks based on this rule
    level_14 = good for ending around bloodshot ramparts
    level_20 = good for ending around thousand cuts or level 15 dlcs and headhunters
    level_30 = removes checks beyond warrior
    """
    display_name = "Max Level Checks"
    option_none = 0
    alias_keep = 0
    alias_off = 0
    alias_false = 0
    alias_uncapped = 0
    option_level_14 = 14
    option_level_20 = 20
    option_level_30 = 30
    default = 0

class DeathLink(Toggle):
    display_name = "Death Link"

# death_link_punishment
class DeathLinkPunishment(Choice):
    """
    If DeathLink is off, this option does nothing.
    damage = take near-fatal damage when a DeathLink is received.
    ffyl = instantly enter "fight for your life" mode when a DeathLink is received.
    death = instantly die when a DeathLink is received.
    """
    display_name = "Death Link Punishment"
    option_damage = 0
    option_ffyl = 1
    option_death = 2
    default = 1

# death_link_send_mode
class DeathLinkSendMode(Choice):
    """
    If DeathLink is off, this option does nothing.
    death = Send a DeathLink when you die
    ffyl = Send a DeathLink whenever you fall into "fight for your life" mode
    save_quit = Send a DeathLink whenever you save quit
    save_quit_and_death = Send a DeathLink on save quit and on death
    save_quit_and_ffyl = Send a DeathLink on save quit and when falling into ffyl
    """
    display_name = "Death Link Send Mode"
    option_death = 0
    option_ffyl = 1
    option_save_quit = 2
    option_save_quit_and_death = 3
    option_save_quit_and_ffyl = 4
    default = 0

# class DropChanceMultiplier(Range):
#     """Runs the drop loot function extra times when any enemy dies. Multipliers will be added as items."""
#     display_name = "Drop Chance Multipliers"
#     range_start = 0
#     range_end = 3
#     default = 3

# class LegendaryDropRandomizer(Toggle):
#     """Legendary drops will be removed from loot pools and replaced with checks."""
#     display_name = "Legendary Drop Randomizer"
#
#
# class NamedEnemyRandomizer(Toggle):
#     """Named Enemies without legendary drops like Bone Head 2.0, Bad Maw, and W4R-D3N
#     will also have checks in their loot pools."""
#     display_name = "Named Enemy Randomizer"
#
#
# class RandomLegendariesReceived(Toggle):
#     """Receive random legendaries."""
#     display_name = "Legendary Drop Randomizer"

@dataclass
class Borderlands2Options(PerGameCommonOptions):
    goal: Goal
    custom_goal: CustomGoal
    delete_starting_gear: DeleteStartingGear
    gear_licenses: GearLicenses
    receive_gear: ReceiveGearItems
    filler_gear: FillerGear
    filler_item_rotation: FillerItemRotation
    level_up_checks: LevelUpChecks
    named_enemy_checks: NamedEnemyChecks
    vault_symbols: VaultSymbols
    vending_machines: VendingMachines
    entrance_locks: EntranceLocks
    fully_unlocked_mode: FullyUnlockedMode
    progressive_travel_groups: ProgressiveTravelGroups
    backpack_pool: BackpackPool
    jump_checks: JumpChecks
    max_jump_height: MaxJumpHeight
    sprint_checks: SprintChecks
    max_sprint_speed: MaxSprintSpeed
    spawn_traps: SpawnTraps
    quest_completion_checks: QuestCompletionChecks
    quest_reward_items: QuestRewardItems
    generic_mob_checks: GenericMobChecks
    gear_rarity_checks: GearRarityChecks
    challenge_checks: ChallengeChecks
    chest_checks: ChestChecks
    remove_coop_checks: RemoveCoopChecks
    remove_missable_checks: RemoveMissableChecks
    # fill_extra_checks_with: FillExtraChecksWith
    # legendary_rando: LegendaryDropRandomizer
    # named_enemy_rando: NamedEnemyRandomizer
    # drop_multiplier_amt: DropChanceMultiplier
    remove_ffs_checks: RemoveFFSChecks
    remove_tina_checks: RemoveTinaChecks
    remove_torgue_checks: RemoveTorgueChecks
    remove_scarlett_checks: RemoveScarlettChecks
    remove_hammerlock_checks: RemoveHammerlockChecks
    remove_digi_peak_checks: RemoveDigiPeakChecks
    remove_headhunter_checks: RemoveHeadhunterChecks
    remove_base_game_checks: RemoveBaseGameChecks
    remove_specific_region_checks: RemoveSpecificRegionChecks
    remove_locations: RemoveLocations
    include_locations: IncludeLocations
    remove_raidboss_checks: RemoveRaidbossChecks
    character_selected: Character
    always_on_level: AlwaysOnLevel
    max_level_checks: MaxLevelChecks
    death_link: DeathLink
    death_link_punishment: DeathLinkPunishment
    death_link_send_mode: DeathLinkSendMode
    start_inventory_from_pool: StartInventoryPool
