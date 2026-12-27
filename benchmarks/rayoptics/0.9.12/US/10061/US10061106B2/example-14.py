"""US10061106B2/example-14: zoom lens, 17 elements, 12.36 to 98.01 mm, f/4.08 to 4.09. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d23, d26
    1: (12.36, 4.08, 0.85, 38.1, 2.36, 4.45),
    2: (34.63, 4.08, 26.38, 14.21, 10.34, 12.89),
    3: (98.01, 4.09, 54.59, 1.3, 20.9, 13.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (0.0, -6.31402e-06, 1.94733e-07, -8.23491e-10, 1.3186e-12, 0.0, 0.0),
    7: (0.0, -3.04438e-05, 1.02028e-07, 1.01245e-09, 2.84462e-13, -6.2994e-14, 1.34598e-16),
    14: (0.0, -1.14806e-05, -4.58752e-08, 9.39748e-11, 5.17355e-13, 0.0, 0.0),
    15: (0.0, 1.22534e-05, -6.09464e-08, 1.78078e-10, 3.23059e-13, 0.0, 0.0),
    23: (0.0, -5.23796e-07, 8.34472e-09, -5.40068e-11, 0.0, 0.0, 0.0),
    29: (0.0, 5.10991e-06, -4.20251e-08, 6.43559e-11, -1.58035e-13, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d23, d26):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (94.366, 2.5, (1.85478, 24.8)),  # 1
        (68.468, 7.1, (1.497, 81.54)),
        (0.0, 0.15, None),
        (63.551, 5.04, (1.497, 81.54)),
        (181.501, d5, None),  # 5
        (3133.633, 1.65, (1.88227, 37.18)),
        (15.184, 7.37, None),
        (-21.101, 1.0, (1.59282, 68.62)),
        (40.498, 4.73, (2.00069, 25.46)),
        (-36.316, 1.25, None),  # 10
        (-20.635, 1.2, (1.83481, 42.73)),
        (-40.395, d12, None),
        (0.0, 1.5, None),  # 13: stop
        (23.84, 4.55, (1.58253, 59.32)),
        (-426.939, 4.68, None),  # 15
        (526.8, 2.98, (1.497, 81.54)),
        (-39.013, 0.5, None),
        (67.963, 1.0, (1.91082, 35.25)),
        (17.675, 5.85, (1.497, 81.54)),
        (-82.478, 1.2, None),  # 20
        (32.342, 0.8, (1.85478, 24.8)),
        (21.913, 3.7, (1.58253, 59.32)),
        (-546.379, d23, None),
        (193.583, 0.9, (1.83481, 42.73)),
        (12.026, 3.04, (1.80809, 22.76)),  # 25
        (19.719, d26, None),
        (30.0, 2.1, (2.001, 29.13)),
        (20.365, 9.83, (1.51593, 64.25)),
        (-31.797, 13.21, None),
        (0.0, 4.0, (1.51633, 64.14)),  # 30
        (0.0, 0.8, None),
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
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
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
