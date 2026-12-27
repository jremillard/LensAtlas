"""US11125983B2/example-5: zoom lens, 23 elements, 20.606 to 119.311 mm, f/3.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26

POSITIONS = {  # focal length, F-number, d15, d22, d25
    1: (20.606, 3.32, 1.4, 48.153, 13.983),
    2: (59.759, 3.32, 41.424, 7.399, 14.713),
    3: (119.311, 3.32, 56.511, 5.367, 1.658),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    16: (0.0, -1.4481371e-20, -2.5903237e-06, 1.1998316e-06, -2.1330702e-07, 1.2774412e-08, 1.1293574e-09, -2.3286593e-10, 1.4115008e-11, 4.6902691e-13, -1.7545686e-13, 9.6716804e-15, 6.594507e-16, -7.7270753e-17, -2.4665172e-19, 2.3248798e-19, -4.1986531e-21, -2.5896754e-22, 7.5912652e-24),
}  # fmt: skip


def rows(d15, d22, d25):
    """Surfaces 1 to 43: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (253.5826, 2.531, (1.7725, 49.6)),  # 1
        (53.81768, 23.129, None),
        (-180.20028, 2.2, (1.6956, 59.05)),
        (469.23063, 0.39, None),
        (88.31529, 4.729, (1.89286, 20.36)),  # 5
        (152.94023, 7.941, None),
        (0.0, 5.533, (1.43875, 94.66)),
        (-164.86161, 0.12, None),
        (332.66846, 5.36, (1.4139, 100.82)),
        (-296.33244, 9.719, None),  # 10
        (95.24421, 2.2, (1.84666, 23.88)),
        (56.12798, 17.214, (1.4139, 100.82)),
        (-109.79647, 0.12, None),
        (74.63984, 6.404, (1.6956, 59.05)),
        (457.0838, d15, None),  # 15
        (54.94839, 1.38, (1.854, 40.38)),
        (25.57782, 6.469, None),
        (-55.95859, 1.05, (1.63246, 63.77)),
        (34.31649, 5.312, None),
        (40.83513, 5.713, (1.5927, 35.31)),  # 20
        (-51.81942, 1.051, (1.59282, 68.62)),
        (-495.00769, d22, None),
        (-43.00115, 1.049, (1.63246, 63.77)),
        (49.63952, 3.475, (1.62588, 35.7)),
        (-249.10097, d25, None),  # 25
        (0.0, 1.539, None),  # 26: stop
        (131.63209, 3.487, (1.86604, 41.39)),
        (-73.79493, 0.199, None),
        (32.6078, 8.461, (1.497, 81.54)),
        (-32.7144, 1.1, (1.89132, 38.87)),  # 30
        (101.77952, 6.88, None),
        (64.91169, 6.6, (1.59925, 38.07)),
        (-43.5484, 1.787, None),
        (94.59216, 1.9, (2.001, 29.13)),
        (84.28881, 10.094, (1.7752, 54.61)),  # 35
        (200.91283, 0.12, None),
        (33.25111, 5.243, (1.43875, 94.66)),
        (-31.4733, 2.0, (2.001, 29.13)),
        (24.60497, 22.219, None),
        (45.41219, 5.506, (1.61354, 44.01)),  # 40
        (-135.47465, 0.0, None),
        (0.0, 2.3, (1.51633, 64.14)),
        (0.0, 33.638, None),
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
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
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
