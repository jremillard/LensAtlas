"""US7158320B2/embodiment-3: zoom lens, 14 elements, 103.35 to 291.85 mm, f/4.65 to 5.81. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, d6, d10, d15, d20, d25
    1: (103.35, 4.65, 3.18, 25.9, 3.28, 26.73, 44.5079),
    2: (173.68, 5.21, 29.07, 10.05, 19.13, 17.28, 53.9639),
    3: (291.85, 5.81, 51.68, 2.66, 26.53, 1.73, 69.4988),
}


def rows(d6, d10, d15, d20, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (137.517, 2.7, (1.805181, 25.4)),  # 1
        (110.315, 0.1, (1.72104, 12.55)),
        (94.141, 7.4, (1.51633, 64.2)),
        (-241.704, 0.2, None),
        (63.269, 4.4, (1.48749, 70.2)),  # 5
        (125.749, d6, None),
        (-70.692, 1.4, (1.834807, 42.7)),
        (37.864, 3.6, None),
        (46.573, 3.5, (1.846658, 23.9)),
        (5731.432, d10, None),  # 10
        (0.0, 5.03, None),  # 11: stop
        (-244.087, 1.6, (1.846658, 23.9)),
        (114.052, 2.6, None),
        (108.677, 4.8, (1.603112, 60.7)),
        (-44.123, d15, None),  # 15
        (76.581, 5.5, (1.48749, 70.2)),
        (-41.037, 1.8, (1.834, 37.2)),
        (-183.385, 0.2, None),
        (70.476, 3.4, (1.607289, 49.2)),
        (-215.479, d20, None),  # 20
        (-246.027, 1.1, (1.834807, 42.7)),
        (41.908, 1.0, None),
        (423.592, 1.2, (1.834807, 42.7)),
        (23.142, 3.2, (1.784718, 25.7)),
        (204.169, d25, None),  # 25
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


# Where the F-number is not given, 4 is used. No result depends on it.
out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / (f_number or 4))
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
