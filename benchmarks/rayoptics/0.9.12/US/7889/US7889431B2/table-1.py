"""US7889431B2/table-1: projection lens, 16 elements, 1 to 1.55 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24

POSITIONS = {  # focal length, F-number, d8, d13, d15, d21, d23, d36
    1: (1, 2.5, 1.1881, 1.9621, 0.7264, 1.1611, 0.0752, -0.0002),
    2: (1.301, 2.5, 0.9041, 1.8072, 0.2638, 0.827, 1.3107, -0.0001),
    3: (1.55, 2.5, 0.6675, 1.7481, 0.3094, 0.1576, 2.2303, -0.0002),
}


def rows(d8, d13, d15, d21, d23, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (7.2656, 0.3865, (1.7725, 49.6)),  # 1
        (109.8433, 0.0188, None),
        (6.4512, 0.1504, (1.497, 81.5)),
        (2.1093, 0.6346, None),
        (0.0, 0.1391, (1.497, 81.5)),  # 5
        (2.2469, 0.771, None),
        (-12.6358, 0.1316, (1.834, 37.2)),
        (3.9859, d8, None),
        (-4.2975, 0.2251, (1.7552, 27.5)),
        (-2.8809, 0.015, None),  # 10
        (4.8203, 0.4078, (1.834, 37.2)),
        (74.8489, 0.4513, None),
        (0.0, d13, None),
        (7.0046, 0.1241, (1.80518, 25.4)),
        (2.711, d15, None),  # 15
        (4.0899, 0.1316, (1.60342, 38)),
        (2.859, 0.1128, None),
        (3.0263, 0.6186, (1.58144, 40.7)),
        (-3.5189, 0.362, None),
        (-5.2141, 0.1316, (1.8061, 40.9)),  # 20
        (40.2257, d21, None),
        (5.6348, 0.3373, (1.497, 81.5)),
        (-3.5773, d23, None),
        (0.0, 0.2619, None),  # 24: stop
        (1.5891, 0.0752, (1.51633, 64.1)),  # 25
        (1.2151, 0.565, None),
        (-1.1576, 0.0771, (1.83481, 42.7)),
        (0.0, 0.0301, None),
        (-6.8321, 0.2493, (1.497, 81.5)),
        (-1.2917, 0.4692, None),  # 30
        (38.5029, 0.408, (1.497, 81.5)),
        (-1.7523, 0.015, None),
        (3.3174, 0.2937, (1.497, 81.5)),
        (-9.0475, 0.8169, None),
        (0.0, 3.3, (1.51633, 64.1)),  # 35
        (0.0, d36, None),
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
