"""US8416505B2/example-9: zoom lens, 11 elements, 4.55 to 140.07 mm, f/3.18 to 7.06. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d6, d11, d17, d19, d21, d25
    1: (4.55, 3.18, 0.31, 21.81, 3.4, 1.75, 5.91, 0.52),
    2: (24.27, 5.24, 13.94, 5.79, 12.91, 2.2, 5.68, 0.6),
    3: (140.07, 7.06, 29.15, 0.9, 9.95, 13.88, 4.12, 0.57),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, 1.05e-04, -6.147e-06, 6.975e-08),
    13: (0.0, -4.512e-04, -9.05e-08, -2.492e-07),
    14: (0.0, 3.188e-04, 0.0, 0.0),
    21: (0.0, 4.834e-04, -4.615e-06, 5.521e-08),
}  # fmt: skip


def rows(d6, d11, d17, d19, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (39.357, 1.1, (1.91082, 35.25)),  # 1
        (23.644, 0.1, None),
        (23.366, 3.46, (1.497, 81.54)),
        (-828.057, 0.15, None),
        (25.151, 2.38, (1.497, 81.54)),  # 5
        (161.378, d6, None),
        (66.195, 0.4, (1.788, 47.37)),
        (7.045, 3.13, None),
        (-9.925, 0.64, (1.80139, 45.45)),
        (11.035, 2.25, (1.92286, 20.88)),  # 10
        (-88.816, d11, None),
        (0.0, 0.3, None),  # 12: stop
        (6.012, 2.18, (1.4971, 81.56)),
        (-18.662, 0.79, None),
        (22.744, 0.7, (1.883, 40.8)),  # 15
        (4.406, 2.71, (1.58313, 59.46)),
        (-28.325, d17, None),
        (-39.619, 0.4, (1.59282, 68.63)),
        (8.516, d19, None),
        (205.026, 2.84, (1.51633, 64.14)),  # 20
        (-8.832, d21, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.4, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, d25, None),  # 25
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
