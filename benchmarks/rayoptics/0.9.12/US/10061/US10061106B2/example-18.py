"""US10061106B2/example-18: zoom lens, 17 elements, 12.36 to 97.97 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d23, d26, d29
    1: (12.36, 4.08, 0.76, 36.87, 2.8, 4.57, 12.74),
    2: (34.63, 4.07, 24.64, 13.35, 11.28, 12.63, 11.88),
    3: (97.97, 4.08, 53.6, 1.3, 21.67, 12.9, 10.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -1.59702e-06, 4.07266e-08, -3.08315e-11, -4.5169e-14, 0.0),
    7: (0.0, -2.16368e-05, -1.80689e-08, 2.53431e-10, -2.20429e-12, 3.51364e-14),
    14: (0.0, -7.9835e-06, -2.95058e-08, 4.84105e-11, -6.176e-14, 0.0),
    15: (0.0, 1.15167e-05, -3.594306e-08, 5.13666e-11, 0.0, 0.0),
    23: (0.0, 7.42561e-06, 2.6348e-09, -2.84963e-11, 0.0, 0.0),
    29: (0.0, 1.81113e-06, -6.95321e-08, 2.31304e-10, -5.68376e-13, 0.0),
}  # fmt: skip


def rows(d5, d12, d23, d26, d29):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (95.079, 2.5, (1.85478, 24.8)),  # 1
        (68.232, 7.15, (1.497, 81.54)),
        (-3617.707, 0.15, None),
        (61.43, 4.97, (1.497, 81.54)),
        (170.088, d5, None),  # 5
        (258.176, 1.65, (1.88227, 37.18)),
        (14.511, 7.55, None),
        (-21.242, 1.0, (1.43875, 94.93)),
        (37.222, 3.8, (1.92286, 20.88)),
        (-89.968, 1.65, None),  # 10
        (-23.138, 1.2, (1.883, 40.76)),
        (-35.361, d12, None),
        (0.0, 1.5, None),  # 13: stop
        (25.48, 4.11, (1.58253, 59.32)),
        (-428.292, 5.56, None),  # 15
        (49.37, 3.66, (1.43875, 94.93)),
        (-50.004, 0.1, None),
        (48.458, 1.0, (1.91082, 35.25)),
        (16.45, 3.59, (1.497, 81.54)),
        (50.864, 1.1, None),  # 20
        (25.537, 0.8, (1.85478, 24.8)),
        (17.931, 4.94, (1.58253, 59.32)),
        (-72.348, d23, None),
        (97.559, 0.9, (1.83481, 42.71)),
        (11.406, 3.1, (1.8081, 22.76)),  # 25
        (17.138, d26, None),
        (30.229, 1.2, (2.001, 29.13)),
        (21.727, 9.0, (1.51593, 64.25)),
        (-35.062, d29, None),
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
