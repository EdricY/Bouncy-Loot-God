import settings

from typing import List, Any, ClassVar, Union
from settings import FilePath

from BaseClasses import Item, ItemClassification, Region, Tutorial, LocationProgressType, MultiWorld
from worlds.AutoWorld import WebWorld, World
from worlds.LauncherComponents import components, Component, launch_subprocess, Type
from .Rules import set_world_rules
from rule_builder.rules import True_, CanReachLocation, Has, Rule
from rule_builder.cached_world import CachedRuleBuilderWorld

from .Locations import Borderlands2Location, location_data_table, location_name_to_id, location_descriptions, bl2_base_id
from .Items import Borderlands2Item
from .Options import Borderlands2Options
from .Regions import region_data_table, progressive_travel_dict, progressive_travel_items
from .archi_defs import loc_name_to_id, item_id_to_name, gear_data_table, item_data_table, item_name_to_id as item_name_to_raw_id, BL2ArchiData
from .Tracker import bl2_map_tracker_index, ut_tracker_item_layouts
import random
from copy import deepcopy

VERSION = "0.5.6"

class UTPackPath(FilePath):
    required = False
    ut_dialog_name = "Select PopTracker Pack (optional)"

class Borderlands2Settings(settings.Group):
    ut_pack_path: Union[UTPackPath, str] = UTPackPath()

class Borderlands2WebWorld(WebWorld):
    theme = "ice"

    tutorials = [Tutorial(
        "Multiworld Setup Guide",
        "A guide to setting up Borderlands 2 for Multiworld.",
        "English",
        "setup_en.md",
        "setup/en",
        ["EdricY"]
    )]


def launch_client(*args):
    from .Client import launch
    launch_subprocess(launch, name='Borderlands 2 Client', args=args)


bl2_name = "Borderlands 2"
components.append(Component("Borderlands 2 Client",
                            func=launch_client,
                            component_type=Type.CLIENT,
                            game_name=bl2_name,
                            supports_uri=True))


# class Borderlands2World(CachedRuleBuilderWorld): # causes generation failure. Not sure what I'm doing wrong.
class Borderlands2World(World):
    """
     Borderlands 2 is a looter shooter we all love.
    """

    game = bl2_name
    web = Borderlands2WebWorld()

    # tracker_world for UT PopTracker Pack
    tracker_world: ClassVar = {
        "external_pack_key": "ut_pack_path",
        "map_page_maps": ["maps/maps.json"],
        "map_page_locations": ["locations/MapPlacements.json", "locations/Overworld.json"],
        "map_page_layouts": ["layouts/tabs.json"],
        "item_page_items": ["items/items.json", "items/location_items.json"],
        "item_page_item_layouts": ut_tracker_item_layouts,
        "map_page_setting_key": "Slot:{player}:current_map",
        "map_page_index": bl2_map_tracker_index,
    }

    # UT Yaml-less flag
    ut_can_gen_without_yaml = True

    # Settings
    settings_key = "bl2_settings"
    settings: ClassVar[Borderlands2Settings]
    
    options_dataclass = Borderlands2Options
    options: Borderlands2Options
    location_name_to_id = location_name_to_id
    location_descriptions = location_descriptions
    item_name_to_id = {name: bl2_base_id + id for name, id in item_name_to_raw_id.items()}
    item_name_groups = {
        "Shield": { "License: Common Shield", "License: Uncommon Shield", "License: Rare Shield", "License: VeryRare Shield", "License: Legendary Shield", "License: Seraph Shield", "License: Rainbow Shield", "License: Unique Shield" },
        "GrenadeMod": { "License: Common GrenadeMod", "License: Uncommon GrenadeMod", "License: Rare GrenadeMod", "License: VeryRare GrenadeMod", "License: Legendary GrenadeMod", "License: Seraph GrenadeMod", "License: Rainbow GrenadeMod", "License: Unique GrenadeMod" },
        "ClassMod": { "License: Common ClassMod", "License: Uncommon ClassMod", "License: Rare ClassMod", "License: VeryRare ClassMod", "License: Legendary ClassMod" },
        "Relic": { "License: Common Relic", "License: Uncommon Relic", "License: Rare Relic", "License: VeryRare Relic", "License: E-Tech Relic", "License: Seraph Relic", "License: Rainbow Relic", "License: Unique Relic" },
        "Pistol": { "License: Common Pistol", "License: Uncommon Pistol", "License: Rare Pistol", "License: VeryRare Pistol", "License: E-Tech Pistol", "License: Legendary Pistol", "License: Seraph Pistol", "License: Pearlescent Pistol", "License: Unique Pistol" },
        "Shotgun": { "License: Common Shotgun", "License: Uncommon Shotgun", "License: Rare Shotgun", "License: VeryRare Shotgun", "License: E-Tech Shotgun", "License: Legendary Shotgun", "License: Seraph Shotgun", "License: Rainbow Shotgun", "License: Pearlescent Shotgun", "License: Unique Shotgun" },
        "SMG": { "License: Common SMG", "License: Uncommon SMG", "License: Rare SMG", "License: VeryRare SMG", "License: E-Tech SMG", "License: Legendary SMG", "License: Seraph SMG", "License: Rainbow SMG", "License: Pearlescent SMG", "License: Unique SMG" },
        "SniperRifle": { "License: Common SniperRifle", "License: Uncommon SniperRifle", "License: Rare SniperRifle", "License: VeryRare SniperRifle", "License: E-Tech SniperRifle", "License: Legendary SniperRifle", "License: Seraph SniperRifle", "License: Rainbow SniperRifle", "License: Pearlescent SniperRifle", "License: Unique SniperRifle" },
        "AssaultRifle": { "License: Common AssaultRifle", "License: Uncommon AssaultRifle", "License: Rare AssaultRifle", "License: VeryRare AssaultRifle", "License: E-Tech AssaultRifle", "License: Legendary AssaultRifle", "License: Seraph AssaultRifle", "License: Rainbow AssaultRifle", "License: Pearlescent AssaultRifle", "License: Unique AssaultRifle" },
        "RocketLauncher": { "License: Common RocketLauncher", "License: Uncommon RocketLauncher", "License: Rare RocketLauncher", "License: VeryRare RocketLauncher", "License: E-Tech RocketLauncher", "License: Legendary RocketLauncher", "License: Seraph RocketLauncher", "License: Rainbow RocketLauncher", "License: Pearlescent RocketLauncher", "License: Unique RocketLauncher" },
        "TravelUnlocks": {item for item in item_data_table if item.startswith("Travel: ")},
        "ProgressiveTravelUnlocks": { "Progressive Travel: Base Game", "Progressive Travel: Side Area", "Progressive Travel: Fight For Sanctuary DLC", "Progressive Travel: Tina DLC", "Progressive Travel: Torgue DLC", "Progressive Travel: Scarlett DLC", "Progressive Travel: Hammerlock DLC", "Progressive Travel: Headhunters" },
        "BlackMarketSDUs": { "Max Ammo Pistol", "Max Ammo Shotgun", "Max Ammo SMG", "Max Ammo SniperRifle", "Max Ammo AssaultRifle", "Max Ammo RocketLauncher", "Max Grenade Count", "Backpack Upgrade", "Infinite Backpack", "Progressive Weapon Slot" },
        "AbilityUnlocks": { "Progressive Jump", "Melee", "Crouch", "Progressive Sprint", "Vehicle Fire", "3 Skill Points", "3 Skill Points (p)", "Progressive Money Cap" },
    }
    # explicit_indirect_conditions = False # testing with this, hopefully can remove it later

    def __init__(self, multiworld: MultiWorld, player: int):
        super(Borderlands2World, self).__init__(multiworld, player)
        self.filler_gear_names = []
        self.restricted_regions = set()
        self.goals = set()  # without base id
        self.skill_pts_total = 0
        self.filler_counter = 0
        
        self.filler_sdu_dict = {
            "Max Ammo Pistol": 7,
            "Max Ammo Shotgun": 7,
            "Max Ammo SMG": 7,
            "Max Ammo SniperRifle": 7,
            "Max Ammo AssaultRifle": 7,
            "Max Ammo RocketLauncher": 7,
            "Max Grenade Count": 7,
            "Backpack Upgrade": 9,
            # "Bank Storage Upgrade": 9,
        }

        self.rules_dict = dict()

    def try_get_entrance(self, entrance_name):
        try:
            return self.multiworld.get_entrance(entrance_name, self.player)
        except KeyError:
            # print("couldn't find entrance: " + entrance_name)
            return None

    def try_get_location(self, loc_name):
        try:
            return self.multiworld.get_location(loc_name, self.player)
        except KeyError:
            # print("couldn't find location: " + loc_name)
            return None

    def try_get_region(self, reg_name):
        try:
            return self.multiworld.get_region(reg_name, self.player)
        except KeyError:
            # print("couldn't find location: " + reg_name)
            return None

    # attempt to add rule at spot. spot can be a location, entrance, or str.
    # rules are added to a dictionary and applied to the corresponding location/entrance at the end of set_rules
    def try_add_rule(self, spot, rule, combine="and"):
        if spot is None:
            return
        if isinstance(spot, str):
            spot_str = spot
        else:
            spot_str = spot.name

        try:
            r = rule
            if spot_str in self.rules_dict:
                if combine == "or":
                    r = self.rules_dict[spot_str] | rule
                else:
                    r = self.rules_dict[spot_str] & rule
            self.rules_dict[spot_str] = r
        except Exception as e:
            print(f"failed setting rule at {spot}")
            print(e)
            pass

    def get_rule(self, spot):
        return self.rules_dict.get(str(spot))

    def generate_early(self):
        # Implement Universal Tracker support - reset all options to those from interpret_slot_data if applicable.
        if hasattr(self.multiworld, "re_gen_passthrough"):
            if bl2_name in self.multiworld.re_gen_passthrough:
                for key, val in self.multiworld.re_gen_passthrough[bl2_name].items():
                    try:
                        getattr(self.options, key).value = val
                    except AttributeError:
                        pass

        if self.options.remove_ffs_checks.value == 1:
            self.restricted_regions.update([region for region in region_data_table if region_data_table[region].dlc_group == "ffs"])

        if self.options.remove_tina_checks.value == 1:
            self.restricted_regions.update([region for region in region_data_table if region_data_table[region].dlc_group == "tina"])

        if self.options.remove_torgue_checks.value == 1:
            self.restricted_regions.update([region for region in region_data_table if region_data_table[region].dlc_group == "torgue"])

        if self.options.remove_scarlett_checks.value == 1:
            self.restricted_regions.update([region for region in region_data_table if region_data_table[region].dlc_group == "scarlett"])

        if self.options.remove_hammerlock_checks.value == 1:
            self.restricted_regions.update([region for region in region_data_table if region_data_table[region].dlc_group == "hammerlock"])

        if self.options.remove_digi_peak_checks.value == 1:
            self.restricted_regions.update([region for region in region_data_table if region_data_table[region].dlc_group == "digi"])

        if self.options.remove_base_game_checks.value == 1:
            self.restricted_regions.update([region for region in region_data_table if region_data_table[region].dlc_group == "basegame"])
            self.restricted_regions.update([region for region in region_data_table if region_data_table[region].dlc_group == "basegame_side"])

        if self.options.remove_headhunter_checks.value == 1:
            self.restricted_regions.update([region for region in region_data_table if region_data_table[region].dlc_group == "headhunter"])

        if self.options.remove_specific_region_checks:
            self.restricted_regions.update(self.options.remove_specific_region_checks.value)

        all_filler_gear = [key for key in item_data_table.keys() if key.startswith("Filler Gear: ")]
        unique_filler = [key for key in all_filler_gear if key.replace("Filler Gear: ", "") not in gear_data_table]
        non_unique_filler = [key for key in all_filler_gear if key.replace("Filler Gear: ", "") in gear_data_table]

        if self.options.filler_gear.value == 1:  # unique
            self.filler_gear_names = unique_filler
        elif self.options.filler_gear.value == 2:  # rarity_groups
            self.filler_gear_names = non_unique_filler
        elif self.options.filler_gear.value == 3:  # both
            self.filler_gear_names = all_filler_gear
        else:  # none
            self.filler_gear_names = []

        self.filler_gear_names = [f for f in self.filler_gear_names if item_data_table[f].region not in self.restricted_regions]

        if set(self.options.filler_item_rotation.value).issubset(set(["sdu", "gear", "3 Skill Points"])):
            print("BL2 Filler Pool is made of only exhastible elements. Consider changing filler_item_rotation.")

        if self.options.backpack_pool.value == 1:
            self.filler_sdu_dict["Backpack Upgrade"] = 10
        if self.options.backpack_pool.value == 2:
            self.filler_sdu_dict["Backpack Upgrade"] = 0
        if self.options.backpack_pool.value == 3:
            self.filler_sdu_dict["Backpack Upgrade"] = 0
            self.options.start_inventory.value["Infinite Backpack"] = 1

        # if self.options.remove_raidboss_checks.value == 1:
        #     self.restricted_regions.update(["WingedStorm", "WrithingDeep","TerramorphousPeak"])

        # goal setup
        if self.options.goal.value == 1:
            self.goals = {"Enemy: W4R-D3N"}
        elif self.options.goal.value == 2:
            self.goals = {"Enemy: Face McShooty"}
        elif self.options.goal.value == 3:
            self.goals = {"Enemy: Saturn"}
        elif self.options.goal.value == 4:
            self.goals = {"Enemy: Warrior"}
        elif self.options.goal.value == 5:
            self.goals = {"Enemy: Terramorphous the Invincible"}
        else:
            for goal_name in self.options.custom_goal.value:
                if goal_name not in loc_name_to_id:
                    raise Exception(f"Goal [{goal_name}] not found in location table")
                self.goals.add(goal_name) # without base id

        for goal_name in self.goals:
            self.options.include_locations.value.add(goal_name)

        if len(self.goals) == 0:
            raise Exception("No goals selected.")

    def is_gear_license_excluded(self, name: str) -> bool:
        if self.options.gear_licenses.value <= 3 and name.startswith("License: Rainbow"):
            return True
        if self.options.gear_licenses.value <= 2 and name.startswith("License: Pearlescent"):
            return True
        if self.options.gear_licenses.value <= 1 and name.startswith("License: Seraph"):
            return True
        if self.options.gear_licenses.value == 0 and name.startswith("License: "):
            return True
        return False

    def create_event(self, name: str) -> Borderlands2Item:
        return Borderlands2Item(name, ItemClassification.progression, None, self.player)
    
    def create_event_at(self, name: str, region_name: str) -> Borderlands2Item:
        reg = self.try_get_region(region_name)
        loc = Borderlands2Location(self.player, name, None, reg)
        item = self.create_event(name)
        loc.place_locked_item(item)
        reg.locations.append(loc)
        return (item, loc)

    def create_item(self, name: str) -> Borderlands2Item:
        item_data = item_data_table[name]
        kind_str = item_data.item_kind
        kind = ItemClassification[kind_str]
        return Borderlands2Item(name, kind, self.item_name_to_id[name], self.player) # note: self.item_name_to_id includes bl2_base_id

    def create_filler(self) -> Borderlands2Item:
        if not self.options.filler_item_rotation.value:
            return self.create_item("10 Eridium")
        self.filler_counter += 1

        num_branches = len(self.options.filler_item_rotation.value)
        branch = self.filler_counter % num_branches
        attempts = 0
        while attempts < 10:
            attempts += 1
            item_name = self.options.filler_item_rotation.value[branch]

            if item_name == "sdu":
                max_value = max(self.filler_sdu_dict.values())
                if max_value > 0:
                    max_items = [item for item, value in self.filler_sdu_dict.items() if value == max_value]
                    filler_sdu = random.choice(max_items)
                    self.filler_sdu_dict[filler_sdu] -= 1
                    return self.create_item(filler_sdu)

            elif item_name == "gear":
                if self.filler_gear_names:
                    gear_name = random.choice(self.filler_gear_names)
                    self.filler_gear_names.remove(gear_name)
                    return self.create_item(gear_name)

            elif item_name == "3 Skill Points":
                if self.skill_pts_total < 120:
                    self.skill_pts_total += 3
                    return self.create_item("3 Skill Points")

            else:
                return self.create_item(item_name)

            # nothing returned yet, pick a new branch for next attempt
            skip_amt = self.filler_counter // num_branches # skip forward by amount of times this entry has been selected
            skip_amt = (skip_amt % (num_branches - 1)) + 1 # mod by len-1 to avoid jumping to self
            branch = (branch + skip_amt) % (num_branches)

        print("BL2 Filler Pool Exhausted... consider changing filler_item_rotation")
        return self.create_item("10 Eridium") # fallback if all attempts failed

    def create_items(self) -> None:
        item_pool: List[Borderlands2Item] = []
        item_pool += [self.create_item(name) for name in item_data_table.keys()]  # 1 of everything to start
        item_pool += [self.create_item("Progressive Weapon Slot")]  # 2 total weapon slots
        item_pool += [self.create_item("Progressive Money Cap") for _ in range(7)]  # money cap is 8 stages
        item_pool += [self.create_item("3 Skill Points") for _ in range(7)]  # hit 27 at least
        self.skill_pts_total += 3 * 9 # 1 progressive + 8 filler
        self.filler_sdu_dict = { k : v-1 for k, v in self.filler_sdu_dict.items() } # decrement filler sdus by 1

        # setup jump checks
        if self.options.jump_checks.value == 0:
            # remove jump check
            item_pool = [item for item in item_pool if not item.name == "Progressive Jump"]
        else:
            # add num checks - 1
            jumps_to_add = self.options.jump_checks.value - 1
            item_pool += [self.create_item("Progressive Jump") for _ in range(jumps_to_add)]

        # setup sprint checks
        if self.options.sprint_checks.value == 0:
            # remove sprint check
            item_pool = [item for item in item_pool if not item.name == "Progressive Sprint"]
        else:
            # add num checks - 1
            sprints_to_add = self.options.sprint_checks.value - 1
            item_pool += [self.create_item("Progressive Sprint") for _ in range(sprints_to_add)]

        # setup trap spawns
        if self.options.spawn_traps.value == 0:
            # remove trap spawns
            item_pool = [item for item in item_pool if not item.name.startswith("Trap Spawn: ")]
        else:
            # add num traps - 1
            traps_to_add = self.options.spawn_traps.value - 1
            trap_items = [item for item in item_pool if item.name.startswith("Trap Spawn: ")]
            trap_items = trap_items * traps_to_add
            item_pool += trap_items

        # remove existing progressive travel items, handled later
        item_pool = [item for item in item_pool if not item.name.startswith("Progressive Travel: ")]

        restricted_travel_items = [region_data_table[r].travel_item_name for r in self.restricted_regions]

        new_pool = []

        # reconstruct pool based on remaining options
        for item in item_pool:
            item_data = item_data_table[item.name]

            # skip filler gear for now
            if item.name.startswith("Filler Gear"):
                continue
            # skip override items (should only be used in yaml)
            if item.name.startswith("Override"):
                continue

            # skip travel items
            if item.name.startswith("Travel: "):
                if self.options.entrance_locks.value == 0:
                    continue
                if item.name in restricted_travel_items: # skip restricted region Travel Items
                    continue

            if item.name.startswith("Reward"):
                # skip quest rewards
                if self.options.quest_reward_items.value == 0:
                    continue
                # skip non-gear quest rewards
                if self.options.quest_reward_items.value == 2 or self.options.quest_reward_items.value == 4:
                    if item_data_table[item.name].is_non_gear_reward:
                        continue
                # skip quest rewards from restricted regions
                if self.options.quest_reward_items.value == 3 or self.options.quest_reward_items.value == 4:
                    if item_data_table[item.name].region in self.restricted_regions:
                        continue

            # skip gear licenses
            if item.name.startswith("License:") and self.is_gear_license_excluded(item.name):
                continue

            if item.name == "Infinite Backpack" and self.options.backpack_pool.value in (0, 1, 3):
                continue
            if item.name == "Backpack Upgrade" and self.options.backpack_pool.value in (2, 3):
                continue

            # item should be included
            new_pool.append(item)

        item_pool = new_pool

        # replace travel items with progressive travel items
        if len(self.options.progressive_travel_groups.value) > 0:
            for group in self.options.progressive_travel_groups.value:
                for r in progressive_travel_dict[group]:
                    reg = region_data_table.get(r)
                    if not reg:
                        continue
                    i = next((idx for idx, item in enumerate(item_pool) if item.name == reg.travel_item_name), None)
                    if i is not None:
                        item_pool[i] = self.create_item(progressive_travel_items[group])

        # fill leftovers
        location_count = len(self.multiworld.get_unfilled_locations(self.player))
        leftover = location_count - len(item_pool)
        # print("Adding Filler Checks: " + str(leftover))
        for _ in range(leftover):
            item_pool += [self.create_filler()]

        self.multiworld.itempool += item_pool

    # checks if a location_data should be included given current options, ignores location_data.alternates
    def is_location_alt_included(self, location_data: BL2ArchiData) -> bool:
        # start with impossible alt conditions

        # expecting to receive from license...
        if "from_license" in location_data.tags:
            if self.options.receive_gear.value == 0:
                # but receive setting is off
                return False
            if any([self.is_gear_license_excluded(item) for item in location_data.req_items]):
                # but license isn't included
                return False

        # expecting to receive from vanilla quest reward, but quests don't give rewards
        if "from_quest_reward" in location_data.tags and self.options.quest_reward_items.value != 0:
            return False

        # remove unreachable in fully unlocked mode
        if "unlocked_remove" in location_data.tags and self.options.fully_unlocked_mode.value == 1:
            return False

        # fully unlocked mode only
        if "unlocked_only" in location_data.tags and not self.options.fully_unlocked_mode.value == 1:
            return False

        # remove co-op checks
        if self.options.remove_coop_checks.value != 0:
            v = location_data.coop_type
            if v and v <= self.options.remove_coop_checks.value:
                return False

        # remove missable checks
        if self.options.remove_missable_checks.value != 0 and "missable" in location_data.tags:
            return False

        # remove raidboss checks
        if self.options.remove_raidboss_checks.value == 1 and "raidboss" in location_data.tags:
            return False

        # remove checks above max level
        if self.options.max_level_checks.value != 0:
            if location_data.level and location_data.level > self.options.max_level_checks.value:
                return False

        # region or other required region is restricted
        if location_data.region in self.restricted_regions:
            return False
        for r in location_data.other_req_regions:
            if r in self.restricted_regions:
                return False
        for r in location_data.story_req_regions:
            if r in self.restricted_regions:
                return False
        return True

    # checks if at least one alternative is possible for a location
    def is_location_included(self, location_name: str) -> bool:
        location_data = location_data_table[location_name]
        # included_locations, ignore other rules and include
        if self.options.include_locations.value:
            if location_name in self.options.include_locations.value:
                return True

        # this location is specifically removed
        if self.options.remove_locations.value:
            if location_name in self.options.remove_locations.value:
                return False

        # remove symbols
        if self.options.vault_symbols.value in (0, 2):
            if location_name.startswith("Symbol"):
                return False
            if self.options.vault_symbols.value == 0 and location_name.endswith("Cult of the Vault"):
                return False

        # remove vending machines
        if self.options.vending_machines.value == 0 and location_name.startswith("Vending"):
            return False

        # remove quests
        if self.options.quest_completion_checks.value != 1 and location_name.startswith("Quest"):
            if self.options.quest_completion_checks.value == 0:
                return False
            elif self.options.quest_completion_checks.value == 2 and "story" not in location_data.tags:
                return False
            elif self.options.quest_completion_checks.value == 3 and "story" in location_data.tags:
                return False

        # remove generic mob checks
        if self.options.generic_mob_checks.value == 0 and location_name.startswith("Generic"):
            return False

        # remove challenge checks
        if self.options.challenge_checks.value != 1:
            if location_name.startswith("Challenge"):
                location_data = location_data_table[location_name]
                if self.options.challenge_checks.value == 0:
                    return False
                elif self.options.challenge_checks.value == 2 and "reg-based" not in location_data.tags:
                    return False
                elif self.options.challenge_checks.value == 3 and "general" not in location_data.tags:
                    return False

        # remove chest checks
        if self.options.chest_checks.value == 0 and location_name.startswith("Chest "):
            return False

        if self.options.named_enemy_checks.value == 0 and location_name.startswith("Enemy:"):
            return False

        if self.options.level_up_checks.value == 0 and location_name.startswith("Level "):
            return False

        all_alternatives = [location_data_table[location_name]] + location_data_table[location_name].alternates
        for alt in all_alternatives:
            if self.is_location_alt_included(alt):
                return True
        return False

    def create_regions(self) -> None:
        loc_dict = {
            location_name: location_id for location_name, location_id in self.location_name_to_id.items()
        }

        for location_name, location_data in location_data_table.items():
            # check if location is included
            if not self.is_location_included(location_name):
                loc_dict[location_name] = None

            # remove level checks below override level
            if "Override Level 15" in self.options.start_inventory.value:
                if location_name.startswith("Level ") and location_data.level <= 15:
                    loc_dict[location_name] = None
            if "Override Level 30" in self.options.start_inventory.value:
                if location_name.startswith("Level ") and location_data.level <= 30:
                    loc_dict[location_name] = None
            if "Override Level 80" in self.options.start_inventory.value:
                if location_name.startswith("Level ") and location_data.level <= 80:
                    loc_dict[location_name] = None


        # remove rarity checks
        if self.options.gear_rarity_checks.value != 4:
            for gear_name, location_data in gear_data_table.items():
                location_name = gear_name + " Found"
                if self.options.gear_rarity_checks.value <= 3 and gear_name.startswith("Rainbow"):
                    loc_dict[location_name] = None
                elif self.options.gear_rarity_checks.value <= 2 and gear_name.startswith("Pearlescent"):
                    loc_dict[location_name] = None
                elif self.options.gear_rarity_checks.value <= 1 and gear_name.startswith("Seraph"):
                    loc_dict[location_name] = None
                elif self.options.gear_rarity_checks.value == 0 and "gear" in location_data.tags:
                    loc_dict[location_name] = None

        # create regions
        for name, region_data in region_data_table.items():
            region = Region(name, self.player, self.multiworld)
            self.multiworld.regions.append(region)

        # connect regions
        if self.options.fully_unlocked_mode.value:
            menu_region = self.multiworld.get_region("Menu", self.player)
            for name in region_data_table:
                if name == "Menu":
                    continue
                c_region = self.multiworld.get_region(name, self.player)
                exit_name = f"Menu to {c_region.name}"
                menu_region.add_exits({c_region.name: exit_name})
        else:
            for name, region_data in region_data_table.items():
                region = self.multiworld.get_region(name, self.player)
                for c_region_name in region_data.connecting_regions:
                    c_region = self.multiworld.get_region(c_region_name, self.player)
                    exit_name = f"{region.name} to {c_region.name}"
                    region.add_exits({c_region.name: exit_name})

        menu_reg = self.multiworld.get_region("Menu", self.player)
        # add all locations to Menu, region requirements handled in Rules.py
        for name, addr in loc_dict.items():
            if addr is None:
                continue
            loc_data = location_data_table[name]
            menu_reg.add_locations({name: addr}, Borderlands2Location)

        # setup goal locations. place local filler item there (avoids issue of another player collecting it). TODO: maybe replace with "Nothing"
        for goal_name in self.goals:
            self.multiworld.get_location(goal_name, self.player).place_locked_item(self.create_item("$100"))

        # generate region graph (for debugging/visualization)
        # from Utils import visualize_regions
        # print("visualize_regions")
        # visualize_regions(self.multiworld.get_region("Menu", self.player), "my_world.puml")

    def get_filler_item_name(self) -> str:
        return "$100"

    def set_rules(self) -> None:
        set_world_rules(self)

        for spot, rule in self.rules_dict.items():
            if loc := self.try_get_location(spot):
                self.set_rule(loc, rule)
            elif ent := self.try_get_entrance(spot):
                self.set_rule(ent, rule)

        completion_rule = True_()

        for goal_name in self.goals:
            completion_rule = completion_rule & CanReachLocation(goal_name)
        self.set_completion_rule(completion_rule)


    # def pre_fill(self) -> None:
    #     pass

    def fill_slot_data(self):
        slot_data = {
            "version": VERSION,
            "goals": [loc_name_to_id[name] for name in self.goals],
            "delete_starting_gear": self.options.delete_starting_gear.value,
            "gear_licenses": self.options.gear_licenses.value,
            "filler_gear": self.options.filler_gear.value,
            "receive_gear": self.options.receive_gear.value,
            "named_enemy_checks": self.options.named_enemy_checks.value,
            "level_up_checks": self.options.level_up_checks.value,
            "vault_symbols": self.options.vault_symbols.value,
            "vending_machines": self.options.vending_machines.value,
            "entrance_locks": self.options.entrance_locks.value,
            "fully_unlocked_mode": self.options.fully_unlocked_mode.value,
            "progressive_travel_groups": self.options.progressive_travel_groups.value,
            "backpack_pool": self.options.backpack_pool.value,
            "jump_checks": self.options.jump_checks.value,
            "max_jump_height": self.options.max_jump_height.value,
            "sprint_checks": self.options.sprint_checks.value,
            "max_sprint_speed": self.options.max_sprint_speed.value,
            "spawn_traps": self.options.spawn_traps.value,
            "quest_completion_checks": self.options.quest_completion_checks.value,
            "quest_reward_items": self.options.quest_reward_items.value,
            "generic_mob_checks": self.options.generic_mob_checks.value,
            "gear_rarity_checks": self.options.gear_rarity_checks.value,
            "challenge_checks": self.options.challenge_checks.value,
            "chest_checks": self.options.chest_checks.value,
            "remove_missable_checks": self.options.remove_missable_checks.value,
            "remove_coop_checks": self.options.remove_coop_checks.value,
            "remove_ffs_checks": self.options.remove_ffs_checks.value,
            "remove_tina_checks": self.options.remove_tina_checks.value,
            "remove_torgue_checks": self.options.remove_torgue_checks.value,
            "remove_scarlett_checks": self.options.remove_scarlett_checks.value,
            "remove_hammerlock_checks": self.options.remove_hammerlock_checks.value,
            "remove_digi_peak_checks": self.options.remove_digi_peak_checks.value,
            "remove_headhunter_checks": self.options.remove_headhunter_checks.value,
            "remove_base_game_checks": self.options.remove_base_game_checks.value,
            "remove_specific_region_checks": self.options.remove_specific_region_checks.value,
            "restricted_regions": self.restricted_regions,
            "remove_locations": [location_name_to_id[loc] for loc in self.options.remove_locations.value],
            "include_locations": [location_name_to_id[loc] for loc in self.options.include_locations.value],
            "remove_raidboss_checks": self.options.remove_raidboss_checks.value,
            "max_level_checks": self.options.max_level_checks.value,
            "always_on_level": self.options.always_on_level.value,
            "death_link": self.options.death_link.value,
            "death_link_punishment": self.options.death_link_punishment.value,
            "death_link_send_mode": self.options.death_link_send_mode.value,
            "character_selected": self.options.character_selected.value,
        }
        return slot_data

    @staticmethod
    def interpret_slot_data(slot_data: dict[str, Any]) -> dict[str, Any]:
        # Implement Universal Tracker support - interpret the computed fields back to their generator values
        loc_id_to_name = {v: k for k, v in location_name_to_id.items()}
        inversed_slot_data = deepcopy(slot_data)
        inversed_slot_data["remove_locations"] = {loc_id_to_name[loc] for loc in slot_data["remove_locations"]}
        inversed_slot_data["include_locations"] = {loc_id_to_name[loc] for loc in slot_data["include_locations"]}

        inversed_slot_data["goal"] = 0 # custom
        inversed_slot_data["custom_goal"] = {loc_id_to_name[loc + bl2_base_id] for loc in slot_data["goals"]}

        return inversed_slot_data
