"""US8526116B2/example-8: zoom lens, 14 elements, 4.98 to 48 mm, f/3.94 to 6.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d8, d14, d15, d23, d26
    1: (4.98, 3.94, 0.5, 13.63, 5.96, 7.54, 1.4),
    2: (14.51, 5.78, 6.96, 7.17, 2.21, 9.28, 3.4),
    3: (48.0, 6.72, 13.36, 0.78, 0.93, 2.55, 11.42),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -4.85472e-05, -2.76697e-07, 1.62474e-09),
    6: (0.0, 5.41766e-06, -2.92562e-07, 6.96116e-10),
    9: (0.0, -3.24125e-04, -1.29326e-05, 5.07407e-07),
    10: (0.0, -1.31262e-03, -4.50253e-05, -5.07424e-06),
    16: (0.0, -3.12822e-07, -1.44759e-05, 5.33715e-07),
    17: (0.0, 6.4075e-05, -2.36056e-05, 7.58035e-07),
    23: (0.0, 7.90058e-04, 2.67963e-05, 1.04453e-06),
    27: (0.0, -1.15807e-03, 1.2102e-04, -4.32818e-06),
    28: (0.0, -7.12582e-04, 1.27701e-04, -4.79005e-06),
}  # fmt: skip


def rows(d8, d14, d15, d23, d26):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-42.747, 0.6, (1.91082, 35.25)),  # 1
        (23.943, 1.39, None),
        (0.0, 12.5, (1.90366, 31.32)),
        (0.0, 0.2, None),
        (33.481, 2.58, (1.4971, 81.56)),  # 5
        (-17.368, 0.2, None),
        (12.954, 2.21, (1.497, 81.61)),
        (-1392.453, d8, None),
        (53.771, 0.45, (1.8061, 40.88)),
        (4.139, 2.54, None),  # 10
        (-8.289, 0.4, (1.7725, 49.6)),
        (-21.707, 0.2, None),
        (20.111, 1.29, (1.92286, 20.88)),
        (-30.027, d14, None),
        (0.0, d15, None),  # 15: stop
        (6.788, 2.05, (1.58313, 59.38)),
        (28.602, 0.2, None),
        (9.382, 2.24, (1.51633, 64.14)),
        (-8.664, 0.41, (1.804, 46.57)),
        (53.177, 0.91, None),  # 20
        (16.166, 0.4, (1.91082, 35.25)),
        (5.106, 2.49, (1.4971, 81.56)),
        (-16.079, d23, None),
        (-18.147, 1.02, (1.5927, 35.31)),
        (-7.692, 0.4, (1.883, 40.8)),  # 25
        (40.447, d26, None),
        (25.99, 2.08, (1.53071, 55.69)),
        (-14.11, 0.6, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.4, None),  # 30
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),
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
