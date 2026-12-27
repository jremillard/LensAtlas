"""US10061106B2/example-12: zoom lens, 17 elements, 12.36 to 98.01 mm, f/4.08 to 4.07. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d23, d26
    1: (12.36, 4.08, 0.62, 35.39, 2.56, 4.71),
    2: (34.63, 4.08, 21.29, 11.67, 11.06, 12.59),
    3: (98.01, 4.07, 52.51, 1.3, 18.35, 12.86),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -2.09906e-06, 1.693e-07, -7.61489e-10, 1.42413e-12),
    7: (0.0, -2.63401e-05, 1.05588e-07, 8.58335e-10, -4.56534e-12),
    14: (0.0, -9.76379e-06, 4.51506e-09, -2.24038e-10, 0.0),
    15: (0.0, 2.13406e-05, -4.11329e-09, -2.02182e-10, 0.0),
    23: (0.0, 7.55568e-06, 1.1069e-08, 3.53798e-11, 0.0),
    29: (0.0, 2.96901e-06, -5.66675e-08, 2.18503e-10, -5.85823e-13),
}  # fmt: skip


def rows(d5, d12, d23, d26):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (93.435, 2.3, (1.85478, 24.8)),  # 1
        (67.476, 7.36, (1.497, 81.54)),
        (-4070.905, 0.15, None),
        (58.563, 5.22, (1.497, 81.54)),
        (169.257, d5, None),  # 5
        (435.257, 1.5, (1.88202, 37.22)),
        (14.713, 7.45, None),
        (-19.285, 1.2, (1.618, 63.4)),
        (38.636, 4.64, (2.00069, 25.46)),
        (-35.1, 1.62, None),  # 10
        (-18.834, 1.3, (1.883, 40.76)),
        (-32.239, d12, None),
        (0.0, 1.5, None),  # 13: stop
        (21.901, 4.33, (1.58313, 59.38)),
        (-264.54, 3.44, None),  # 15
        (89.201, 3.34, (1.53775, 74.7)),
        (-40.822, 0.4, None),
        (70.377, 1.0, (1.91082, 35.25)),
        (15.392, 3.47, (1.497, 81.54)),
        (40.91, 1.2, None),  # 20
        (23.876, 0.8, (1.85478, 24.8)),
        (17.038, 5.25, (1.58313, 59.38)),
        (-52.928, d23, None),
        (174.914, 0.9, (1.83481, 42.73)),
        (11.062, 3.34, (1.80809, 22.76)),  # 25
        (18.825, d26, None),
        (30.0, 1.3, (2.001, 29.13)),
        (21.715, 9.68, (1.497, 81.54)),
        (-32.034, 12.0, None),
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
