"""US10895714B2/table-3: zoom lens, 21 elements, 72.23 to 192.61 mm, f/2.86 to 2.87. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20

POSITIONS = {  # focal length, F-number, d6, d13, d19, d26, d29, d34
    1: (72.23, 2.86, 1.76, 20.65, 39.6, 3.26, 19.13, 6.12),
    2: (140.52, 2.91, 42.9, 7.57, 11.53, 5.33, 16.09, 7.09),
    3: (192.61, 2.87, 58.97, 1.32, 1.71, 3.68, 19.1, 5.73),
}


def rows(d6, d13, d19, d26, d29, d34):
    """Surfaces 1 to 38: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (120.056, 3.0, (1.673, 38.15)),  # 1
        (86.093, 11.11, (1.497, 81.54)),
        (6846.686, 6.5, None),
        (83.832, 2.5, (1.67542, 34.82)),
        (63.264, 8.21, (1.497, 81.54)),  # 5
        (237.424, d6, None),
        (275.103, 1.5, (1.804, 46.57)),
        (42.358, 6.18, None),
        (-85.745, 1.4, (1.53775, 74.7)),
        (50.63, 4.8, (1.85478, 24.8)),  # 10
        (1527.793, 2.42, None),
        (-67.236, 1.5, (1.6968, 55.53)),
        (519.433, d13, None),
        (115.262, 5.85, (1.6968, 55.53)),
        (-63.867, 0.15, None),  # 15
        (97.855, 4.02, (1.43875, 94.93)),
        (-215.445, 1.9, None),
        (-62.883, 1.7, (1.8061, 33.27)),
        (-312.899, d19, None),
        (0.0, 2.5, None),  # 20: stop
        (260.0, 4.42, (1.59522, 67.74)),
        (-76.0, 0.2, None),
        (48.352, 5.3, (1.72916, 54.68)),
        (-363.922, 0.64, None),
        (-153.344, 1.6, (1.85478, 24.8)),  # 25
        (155.105, d26, None),
        (-291.41, 4.48, (1.85025, 30.05)),
        (-46.574, 1.6, (1.7725, 49.6)),
        (40.427, d29, None),
        (57.811, 4.22, (1.497, 81.54)),  # 30
        (178.409, 0.9, None),
        (551.539, 2.0, (1.80518, 25.42)),
        (119.956, 8.9, (1.59522, 67.74)),
        (-47.692, d34, None),
        (-46.765, 2.4, (1.60562, 43.7)),  # 35
        (58.751, 4.42, None),
        (81.269, 7.38, (1.90043, 37.37)),
        (-135.685, 54.96, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
