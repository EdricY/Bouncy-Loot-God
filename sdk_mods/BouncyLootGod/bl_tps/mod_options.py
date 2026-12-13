from mods_base import SliderOption

dvd_screen_speed_setting: SliderOption = SliderOption(
    identifier="Trap: Tiny screen Spped",
    value=3,
    min_value=0,
    max_value=6,
    step=1,
    description=(
        "Change the speed of the tiny screen trap incase of motion sickness, 0: no movement 3: default"
    )
)
mod_settings = [
    dvd_screen_speed_setting
]