"""US12287466B2/example-1: zoom lens, 24 elements, 49.06 to 241.37 mm, f/3.33 to 4.29. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 29

POSITIONS = {  # focal length, F-number, d13, d15, d23, d28
    1: (49.06, 3.33, 0.937, 1.2, 4.659, 67.431),
    2: (241.37, 4.29, 42.165, 0.855, 29.895, 1.312),
}


def rows(d13, d15, d23, d28):
    """Surfaces 1 to 45: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (249.4775, 2.418, (1.48749, 70.24)),  # 1
        (58.7428, 1.516, None),
        (58.8521, 4.613, (1.85, 23.06)),
        (96.2814, 7.354, None),
        (-163.0286, 2.001, (1.8515, 40.78)),  # 5
        (260.3096, 0.966, None),
        (271.9161, 6.469, (1.59282, 68.62)),
        (-117.3288, 12.46, None),
        (110.7085, 2.26, (1.84999, 22.5)),
        (57.3436, 9.961, (1.43875, 94.66)),  # 10
        (-905.2974, 0.121, None),
        (69.0919, 6.855, (1.75862, 52.14)),
        (341.9106, d13, None),
        (105.8264, 3.019, (1.515, 78.97)),
        (-2383.8024, d15, None),  # 15
        (120.325, 3.834, (1.58781, 39.22)),
        (-114.2799, 1.2, (1.9, 29.29)),
        (41.6814, 5.043, None),
        (-81.192, 1.2, (1.48411, 86.99)),
        (120.3496, 0.12, None),  # 20
        (72.3078, 5.238, (1.8331, 23.35)),
        (-68.7154, 1.201, (1.85067, 42.93)),
        (-214.0806, d23, None),
        (-76.0385, 1.01, (1.82862, 31.22)),
        (31.7528, 4.323, (1.9, 20.01)),  # 25
        (409.8095, 0.502, None),
        (-422.3158, 1.001, (1.9, 34.08)),
        (157.3193, d28, None),
        (0.0, 2.0, None),  # 29: stop
        (55.61, 3.984, (1.76966, 50.64)),  # 30
        (-259.7606, 0.12, None),
        (31.3186, 9.148, (1.4407, 94.33)),
        (-31.3833, 1.215, (1.93599, 26.63)),
        (99.4054, 7.155, None),
        (405.5298, 4.407, (1.84667, 23.79)),  # 35
        (-38.5614, 5.858, None),
        (30.0914, 4.365, (1.58034, 39.97)),
        (-137.1588, 1.2, (1.92253, 35.65)),
        (19.4709, 1.223, None),
        (22.4227, 3.115, (1.60584, 42.31)),  # 40
        (63.5554, 9.146, None),
        (-20.27, 1.201, (1.71918, 55.54)),
        (-38.9024, 5.0, None),
        (0.0, 2.0, (1.51633, 64.14)),
        (0.0, 30.983, None),  # 45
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
