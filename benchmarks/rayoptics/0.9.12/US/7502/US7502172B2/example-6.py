"""US7502172B2/example-6: zoom lens, 7 elements, 6.5 to 18.6 mm, f/3.3 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d2, d9, d11
    1: (6.5, 3.3, 13.07, 2.82, 2.41),
    2: (10.7, 4.3, 6.93, 6.77, 1.93),
    3: (18.6, 6.0, 1.9, 12.24, 2.95),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (2.0954, 9.9284e-04, 1.4292e-05, -9.7552e-07, 2.0293e-08),
    2: (-100.2558, 6.8011e-04, 2.7395e-05, -1.799e-06, 2.102e-08),
    3: (-3.825, 2.8008e-03, -1.3642e-04, 1.8252e-06, 0.0),
    4: (-324.9321, -1.1098e-03, 2.5674e-04, -3.4578e-05, 0.0),
    10: (178.1632, 5.1733e-04, 0.0, 0.0, 0.0),
    11: (-4.8466, 1.1801e-04, -3.9709e-05, 1.742e-06, -2.2736e-08),
    13: (-14.3108, -6.3158e-04, 1.5915e-04, -3.9176e-06, 0.0),
}  # fmt: skip


def rows(d2, d9, d11):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-10.66, 0.9, (1.497, 81.54)),  # 1
        (38.12, d2, None),
        (5.12, 1.38, (1.8061, 40.92)),
        (-30.3, 0.1, None),
        (0.0, 0.31, None),  # 5: stop
        (9.69, 1.31, (1.8061, 40.92)),
        (-11.15, 0.01, (1.56384, 60.67)),
        (-11.15, 0.6, (1.80518, 25.42)),
        (3.09, d9, None),
        (220.69, 2.26, (1.52542, 55.78)),  # 10
        (-8.44, d11, None),
        (-264.24, 0.9, (1.52542, 55.78)),
        (-20.73, 0.13, None),
        (0.0, 0.4, (1.54771, 62.84)),
        (0.0, 0.2, None),  # 15
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.36, None),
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
