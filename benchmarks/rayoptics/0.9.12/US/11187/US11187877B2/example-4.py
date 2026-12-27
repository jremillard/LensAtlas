"""US11187877B2/example-4: zoom lens, 29 elements, 10.063 to 455.703 mm, f/2.06 to 4.35. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 29

POSITIONS = {  # focal length, F-number, d4, d10, d12, d19, d23, d28
    1: (10.063, 2.06, 9.473, 1.2, 2.0, 35.878, 101.273, 5.279),
    2: (19.931, 2.06, 7.473, 23.966, 23.722, 5.194, 86.281, 8.467),
    3: (455.703, 4.35, 9.523, 38.482, 98.323, 7.022, 1.039, 0.714),
}


def rows(d4, d10, d12, d19, d23, d28):
    """Surfaces 1 to 54: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1555.23671, 3.0, (1.804, 46.53)),  # 1
        (146.6547, 1.681, None),
        (150.64334, 15.0, (1.43387, 95.18)),
        (-653.82981, d4, None),
        (233.11537, 7.979, (1.43387, 95.18)),  # 5
        (-14982.54054, 0.12, None),
        (177.80212, 10.006, (1.43387, 95.18)),
        (-37666.92429, 0.12, None),
        (124.79361, 13.158, (1.43387, 95.18)),
        (-2943.36943, d10, None),  # 10
        (1164.37477, 2.55, (1.53775, 74.7)),
        (209.48974, d12, None),
        (2447.66252, 1.1, (1.86599, 40.63)),
        (24.0397, 7.083, None),
        (-57.97789, 3.008, (1.89999, 20)),  # 15
        (-28.6472, 1.21, (1.88203, 39.72)),
        (265.29611, 0.12, None),
        (52.16908, 3.858, (1.89814, 24.52)),
        (-526.46999, d19, None),
        (-198.09876, 0.96, (1.84548, 43.45)),  # 20
        (115.80831, 2.594, (1.64375, 40.56)),
        (-102.13011, 0.96, (1.8656, 41.44)),
        (-562.30261, d23, None),
        (-132.00616, 3.622, (1.89833, 20.83)),
        (-39.18174, 0.97, (1.89654, 36.84)),  # 25
        (-184.80712, 1.622, None),
        (-60.42866, 0.96, (1.87204, 40.26)),
        (-258.18342, d28, None),
        (0.0, 1.063, None),  # 29: stop
        (833.49031, 4.959, (1.74188, 54.31)),  # 30
        (-56.61697, 1.34, None),
        (118.48209, 8.544, (1.67013, 61.58)),
        (-40.28605, 1.2, (1.90687, 32.92)),
        (-72.4368, 6.422, None),
        (65.54471, 6.566, (1.59692, 68.84)),  # 35
        (-105.26376, 1.28, (1.89796, 20.11)),
        (283.75121, 3.74, None),
        (-65.11129, 1.0, (1.7955, 48.45)),
        (64.48379, 0.12, None),
        (39.60836, 2.628, (1.84243, 24.46)),  # 40
        (64.92014, 59.123, None),
        (189.16806, 3.399, (1.77093, 26.92)),
        (-89.69776, 3.699, None),
        (78.48015, 1.05, (1.89056, 37.73)),
        (28.43213, 5.668, (1.64102, 62.98)),  # 45
        (-278.24025, 1.957, None),
        (-52.11121, 4.332, (1.48749, 70.24)),
        (-21.45472, 0.9, (1.83344, 42.55)),
        (-119.79901, 0.12, None),
        (184.42588, 5.086, (1.48749, 70.24)),  # 50
        (-30.42049, 0.0, None),
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.05)),
        (0.0, 13.143, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
