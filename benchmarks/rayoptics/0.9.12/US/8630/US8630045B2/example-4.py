"""US8630045B2/example-4: zoom lens, 14 elements, 4.83 to 94.28 mm, f/1.66 to 2.88. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d8, d15, d20, d27
    1: (4.83, 1.66, 0.9, 47.64, 19.62, 8.75),
    2: (94.28, 2.88, 45.64, 2.9, 22.6, 5.77),
}


def rows(d8, d15, d20, d27):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (211.1338, 2.0, (1.805181, 25.42)),  # 1
        (61.7034, 3.25, None),
        (161.8932, 5.0, (1.48749, 70.23)),
        (-382.3715, 0.01, None),
        (77.9088, 5.0, (1.496999, 81.54)),  # 5
        (-492.2882, 0.17, None),
        (42.4463, 6.0, (1.622992, 58.16)),
        (332.0792, d8, None),
        (97.0846, 0.8, (1.882997, 40.76)),
        (9.5239, 4.2, None),  # 10
        (-37.046, 0.7, (1.834807, 42.71)),
        (33.6906, 0.2, None),
        (18.4461, 3.81, (1.808095, 22.76)),
        (-35.3258, 0.75, (1.903658, 31.32)),
        (-234.2352, d15, None),  # 15
        (0.0, 3.5, None),  # 16: stop
        (-382.0524, 2.0, (1.688931, 31.07)),
        (-35.0005, 3.49, None),
        (-15.5916, 0.8, (1.882997, 40.76)),
        (-19.3499, d20, None),  # 20
        (-362.3125, 2.8, (1.712995, 53.87)),
        (-27.3851, 0.1, None),
        (33.8792, 4.21, (1.496999, 81.54)),
        (-34.1547, 0.8, (1.92286, 20.88)),
        (1688.4348, 0.1, None),  # 25
        (27.1698, 3.2, (1.622992, 58.16)),
        (125.9499, d27, None),
        (0.0, 12.8, (1.701546, 41.1)),
        (0.0, 3.55, (1.516798, 64.2)),
        (0.0, 2.19, None),  # 30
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
