"""US10061106B2/example-11: zoom lens, 17 elements, 12.28 to 98 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d23, d26
    1: (12.28, 4.08, 0.6, 38.49, 2.56, 5.55),
    2: (34.63, 4.07, 20.72, 11.99, 11.74, 12.75),
    3: (98.0, 4.08, 54.78, 1.3, 19.78, 12.88),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (0.0, -6.23383e-06, 1.01504e-07, -3.40772e-10, 4.60986e-13, 0.0, 0.0),
    7: (0.0, -3.21777e-05, 3.09142e-08, -3.76476e-10, 1.1918e-11, -1.04587e-13, 1.67217e-16),
    14: (0.0, -4.57303e-06, -4.16211e-09, -9.99965e-11, 5.55856e-13, 0.0, 0.0),
    15: (0.0, 1.92873e-05, -1.72071e-08, 1.8839e-11, 0.0, 0.0, 0.0),
    23: (0.0, 9.52491e-06, 8.39073e-10, 6.01858e-11, 0.0, 0.0, 0.0),
    29: (0.0, 2.86058e-06, -7.29324e-08, 2.99285e-10, -1.03066e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d23, d26):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (97.776, 2.5, (1.85478, 24.8)),  # 1
        (70.393, 7.0, (1.497, 81.54)),
        (0.0, 0.15, None),
        (62.473, 5.07, (1.497, 81.54)),
        (182.546, d5, None),  # 5
        (233.595, 2.5, (1.8061, 40.92)),
        (13.697, 8.1, None),
        (-21.099, 1.2, (1.59282, 68.62)),
        (35.528, 3.92, (2.00069, 25.46)),
        (-51.395, 1.69, None),  # 10
        (-20.079, 1.3, (1.83481, 42.73)),
        (-31.621, d12, None),
        (0.0, 1.5, None),  # 13: stop
        (24.177, 4.32, (1.58313, 59.38)),
        (-202.531, 3.92, None),  # 15
        (43.364, 3.76, (1.497, 81.54)),
        (-53.186, 0.5, None),
        (85.412, 1.0, (1.91082, 35.25)),
        (15.74, 3.55, (1.497, 81.54)),
        (45.0, 1.2, None),  # 20
        (25.562, 0.8, (1.85478, 24.8)),
        (18.554, 5.14, (1.58313, 59.38)),
        (-47.6, d23, None),
        (171.263, 0.9, (1.83481, 42.73)),
        (11.122, 3.31, (1.80809, 22.76)),  # 25
        (19.0, d26, None),
        (30.0, 1.3, (2.001, 29.13)),
        (19.782, 9.85, (1.51633, 64.14)),
        (-32.052, 11.4, None),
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
