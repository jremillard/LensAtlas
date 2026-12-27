"""US8630045B2/example-2: zoom lens, 15 elements, 4.05 to 79.03 mm, f/1.66 to 2.88. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d8, d15, d21, d28
    1: (4.05, 1.66, 1.02, 37.3, 15.08, 4.05),
    2: (79.03, 2.88, 36.68, 1.64, 16.07, 3.06),
}


def rows(d8, d15, d21, d28):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (518.7513, 2.0, (1.755199, 27.51)),  # 1
        (54.9743, 6.09, None),
        (86.7609, 7.0, (1.496999, 81.54)),
        (-212.7918, 0.25, None),
        (56.678, 7.7, (1.496999, 81.54)),  # 5
        (-330.2492, 0.15, None),
        (41.2703, 4.4, (1.712995, 53.87)),
        (134.3422, d8, None),
        (70.6765, 0.8, (1.882997, 40.76)),
        (7.8834, 4.4, None),  # 10
        (-23.1451, 0.7, (1.903658, 31.32)),
        (50.2828, 0.2, None),
        (19.2171, 4.5, (1.92286, 20.88)),
        (-22.5407, 0.76, (1.8061, 33.27)),
        (101.3185, d15, None),  # 15
        (0.0, 3.2, None),  # 16: stop
        (61.2722, 1.2, (1.92286, 18.9)),
        (291.2759, 2.51, (1.48749, 70.23)),
        (-20.9485, 1.1, None),
        (-16.6811, 1.2, (1.882997, 40.76)),  # 20
        (-31.0092, d21, None),
        (162.9679, 3.0, (1.618, 63.33)),
        (-24.009, 0.1, None),
        (38.64, 4.21, (1.496999, 81.54)),
        (-21.1675, 0.8, (2.000694, 25.46)),  # 25
        (-158.5227, 0.12, None),
        (29.964, 2.5, (1.620411, 60.29)),
        (-153.5412, d28, None),
        (0.0, 12.8, (1.701546, 41.1)),
        (0.0, 3.55, (1.516798, 64.2)),  # 30
        (0.0, 4.22, None),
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
