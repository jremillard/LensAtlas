"""US8325423B2/example-2: zoom lens, 12 elements, 6.06 to 18.78 mm, f/1.88 to 2.51. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d19, d22
    1: (6.06, 1.88, 0.48, 19.49, 5.81, 3.23),
    2: (12.73, 2.23, 7.72, 6.24, 9.46, 5.18),
    3: (23.49, 2.71, 14.78, 1.19, 16.68, 4.97),
    4: (8.18, 2.0, 2.99, 12.74, 6.78, 4.16),
    5: (18.78, 2.51, 11.7, 2.09, 13.34, 5.91),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.22305e-04, -3.78786e-06, 1.6367e-08, -3.83663e-10),
    7: (0.0, 4.70833e-05, -3.49825e-06, -1.99464e-08, 2.89545e-10),
    11: (-0.862, 5.16574e-05, 1.85386e-07, 0.0, 0.0),
    12: (0.0, 9.42257e-05, 0.0, 0.0, 0.0),
    19: (0.0, 1.62253e-05, 1.15227e-07, 0.0, 0.0),
    20: (0.0, -5.48767e-06, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d19, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (34.234, 1.0, (1.94595, 17.98)),  # 1
        (26.431, 3.4, (1.816, 46.62)),
        (304.697, d3, None),
        (58.742, 1.0, (1.883, 40.76)),
        (8.027, 4.28, None),  # 5
        (-37.316, 1.0, (1.6935, 53.21)),
        (27.854, 1.53, None),
        (25.275, 1.91, (1.92286, 20.88)),
        (-1287.866, d9, None),
        (0.0, 0.5, None),  # 10: stop
        (14.062, 2.11, (1.85135, 40.1)),
        (-229.434, 0.01, None),
        (0.0, 0.16, None),
        (8.396, 2.43, (1.58913, 61.14)),
        (25.547, 0.7, (1.74077, 27.79)),  # 15
        (6.543, 1.66, None),
        (-45.415, 0.7, (1.76182, 26.52)),
        (13.788, 2.5, (1.58313, 59.38)),
        (-12.682, d19, None),
        (14.086, 3.0, (1.7432, 49.34)),  # 20
        (-61.445, 0.8, (1.69895, 30.13)),
        (50.317, d22, None),
        (0.0, 0.5, (1.54771, 62.84)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 25
        (0.0, 1.02, None),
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
