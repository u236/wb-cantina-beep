import os
import time

TEMPO = 60 * 4 / 130
PERIOD = 1e9
PWM = "/sys/class/pwm/pwmchip0/pwm0" if os.path.isdir("/sys/class/pwm/pwmchip0/pwm0") else "/sys/class/pwm/pwmchip0/pwm1"

NOTE = {

    "C5":   523.25,
    "C5#":  554.36,
    "D5":   587.32,
    "D5#":  622.26,
    "E5":   569.26,
    "F5":   698.46,
    "F5#":  739.98,
    "G5":   784.00,
    "G5#":  830.60,
    "A5":   880.00,
    "A5#":  932.32,
    "B5":   987.75,

    "C6":   1046.5,
    "C6#":  1108.7,
    "D6":   1174.6,
    "D6#":  1244.5,
    "E6":   1318.5,
    "F6":   1396.9,
    "F6#":  1480.0,
    "G6":   1568.0,
    "G6#":  1661.2,
    "A6":   1760.0,
    "A6#":  1864.6,
    "B6":   1975.5
}

MELODY = [
    ["A5",  8],
    ["D6",  8],
    ["A5",  8],
    ["D6",  8],
    ["A5",  16],
    ["D6",  8],
    ["A5",  8],
    ["G5#", 16],
    ["A5",  16],
    [None,  16],
    ["A5",  16],
    ["G5#", 16],
    ["A5",  16],
    ["G5",  8],
    ["F5#", 16],
    ["G5",  16],
    ["F5#", 16],
    ["F5",  4],
    ["D5",  8],
    [None,  8],

    ["A5",  8],
    ["D6",  8],
    ["A5",  8],
    ["D6",  8],
    ["A5",  16],
    ["D6",  8],
    ["A5",  8],
    ["G5#", 16],
    ["A5",  16],
    [None,  16],
    ["G5",  16],
    [None,  16],
    ["G5",  16],
    [None,  8],
    ["F5#", 16],
    ["G5",  8],
    ["C6",  8],
    ["A5#", 8],
    ["A5" , 8],
    ["G5",  32 / 3],
    [None,  32],

    ["A5",  8],
    ["D6",  8],
    ["A5",  8],
    ["D6",  8],
    ["A5",  16],
    ["D6",  8],
    ["A5",  8],
    ["G5#", 16],
    ["A5",  16],
    [None,  16],

    ["C6",  16],
    [None,  16],
    ["C6",  16],
    [None,  8],
    ["A5",  16],
    ["G5",  8],
    ["F5",  16 / 3],
    ["D5",  8],
    [None,  16 / 3],
    ["D5",  4],
    ["F5",  4],
    ["A5",  4],
    ["C6",  4],
    ["D6#", 8],
    ["D6",  8],
    ["G5#", 16],
    ["A5",  8],
    ["F5",  8]
]

def play(note):
    if note[0] is None:
        os.system(f"echo 0 > {PWM}/enable")
    else:
        os.system(f"echo {round(PERIOD / NOTE[note[0]])} > {PWM}/period")
        os.system(f"echo 1 > {PWM}/enable")
    if note[1] > 0:
        time.sleep(TEMPO / note[1])

print("These aren't the droids you're looking for.")

play([None,  0])

for step in MELODY:
    play(step)

play([None,  0])
