"""US20170003486A1/example-5: zoom lens, 17 elements, 72 to 290 mm, f/4.16 to 5.83. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d19, d25, d28
    1: (72, 4.16, 1.99, 29.22, 37.95, 11.85, 9.52),
    2: (144, 5.06, 41.81, 17.55, 25.64, 5.73, 39.63),
    3: (290, 5.83, 71.99, 2.44, 22.47, 2.42, 61.21),
}


def rows(d5, d13, d19, d25, d28):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (108.686, 5.15, (1.48749, 70.2)),  # 1
        (0.0, 0.15, None),
        (117.701, 2.1, (1.834, 37.2)),
        (64.332, 7.0, (1.497, 81.5)),
        (740.701, d5, None),  # 5
        (-866.644, 4.65, (1.53172, 48.8)),
        (-43.671, 1.65, (1.51823, 58.9)),
        (-349.361, 4.88, None),
        (-163.831, 1.1, (1.7725, 49.6)),
        (26.373, 3.2, (1.85478, 24.8)),  # 10
        (70.182, 2.33, None),
        (-59.794, 1.05, (1.7725, 49.6)),
        (497.341, d13, None),
        (0.0, 0.98, None),  # 14: stop
        (85.803, 3.25, (1.66672, 48.3)),  # 15
        (-85.803, 0.15, None),
        (55.992, 4.65, (1.48749, 70.2)),
        (-55.992, 1.25, (2.001, 29.1)),
        (-496.53, d19, None),
        (111.592, 1.3, (2.001, 29.1)),  # 20
        (46.446, 1.28, None),
        (122.313, 3.9, (1.48749, 70.2)),
        (-63.603, 0.15, None),
        (40.018, 4.1, (1.6779, 55.3)),
        (-682.473, d25, None),  # 25
        (-129.824, 2.5, (1.80809, 22.8)),
        (-52.519, 1.15, (1.51742, 52.4)),
        (39.368, d28, None),
        (-54.446, 1.55, (1.48749, 70.2)),
        (-109.719, 38.0, None),  # 30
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
