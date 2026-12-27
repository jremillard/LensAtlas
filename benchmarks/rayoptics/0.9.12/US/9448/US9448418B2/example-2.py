"""US9448418B2/example-2: zoom lens, 13 elements, 16.46 to 48.48 mm, f/3.6 to 5.78. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d22, d26
    1: (16.46, 3.6, 0.7, 14.27, 2.2, 2.409839),
    2: (27.93, 4.59, 9.53, 7.8, 12.77, 2.40711),
    3: (48.48, 5.78, 21.85, 3.5, 24.99, 2.393693),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    6: (0.0, 3.7983462e-04, -4.7669514e-04, 1.2923426e-04, -1.4331584e-05, 4.6028189e-08, 5.3354211e-08, 2.8890599e-09, -7.9004021e-11, -1.9212654e-11, -1.6361184e-12, -3.3626876e-14, -3.9834365e-15, -9.201766e-16, -7.6222606e-17, -1.6207022e-17, 5.5948006e-18, 6.4021482e-19, -6.8206237e-20),
    7: (0.0, -1.371351e-04, -1.8513738e-04, 4.4407209e-05, -1.9289691e-06, -7.1751079e-07, 9.5172686e-09, 8.6478543e-09, 6.601015e-10, -2.5529911e-11, -1.1352628e-11, -1.2246918e-12, -1.3081256e-14, 1.2100075e-14, 1.9905151e-15, 1.0147215e-16, -1.7184201e-17, -3.0519672e-18, 2.3099215e-19),
    11: (0.0, 8.211435e-05, 3.6614246e-05, 4.7713523e-05, -7.6044525e-06, -1.7726691e-06, 9.2529202e-07, -1.0318519e-07, 2.4378472e-09, -9.9004763e-10, 1.3072428e-11, 3.1468e-11, 3.7323465e-12, -3.3490212e-13, -7.6450719e-14, -1.5072491e-14, 2.229989e-16, 6.0140766e-16, -4.1905599e-17),
    12: (0.0, 8.3595692e-05, 2.7079843e-04, -4.3006378e-05, 2.8900666e-05, -5.7702563e-06, 2.712062e-07, -7.5099819e-09, 1.9730052e-08, -3.1874785e-10, -4.9589636e-10, -7.1860341e-11, 7.3185676e-12, 6.0578766e-12, -8.0673594e-13, -1.7788432e-14, -1.1716156e-15, 1.3688371e-15, -8.3678512e-17),
    16: (0.0, -2.895211e-04, 2.399747e-04, -2.1646424e-05, 6.5947442e-07, 5.234958e-08, 8.2004698e-10, -6.4096538e-11, -1.6473447e-11, -3.1780447e-12, -7.0899542e-13, -1.2752466e-13, -2.4558084e-15, -3.5184627e-15, 1.5247473e-15, 6.9877083e-16, 8.4448306e-17, -8.9863419e-18, 8.4562781e-18),
    17: (0.0, -6.2156786e-05, 1.7426031e-04, -1.4987524e-05, 8.3858816e-07, -9.6944745e-09, -4.6547635e-10, -9.882636e-12, -2.4443583e-12, -1.0286381e-12, -3.2394496e-13, -7.1484719e-14, -2.2161242e-14, -2.3497226e-15, -1.0562438e-15, 3.1560687e-16, 1.5446758e-16, 5.3836889e-18, -4.2910507e-19),
}  # fmt: skip


def rows(d3, d9, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (49.9105, 1.36, (1.92286, 18.9)),  # 1
        (35.0001, 5.2, (1.83481, 42.73)),
        (167.5423, d3, None),
        (49.8366, 1.0, (1.883, 40.76)),
        (9.6485, 5.4, None),  # 5
        (-85.9339, 1.05, (1.58313, 59.46)),
        (24.1078, 0.1, None),
        (17.3776, 2.5, (1.94595, 17.98)),
        (41.482, d9, None),
        (0.0, 1.3, None),  # 10: stop
        (12.5793, 2.4, (1.80348, 40.44)),
        (36.0651, 1.87, None),
        (-214748.3648, 0.71, (1.8, 29.84)),
        (12.0002, 4.0, (1.497, 81.54)),
        (-11.7909, 2.2, None),  # 15
        (-40.4311, 1.0, (1.58313, 59.46)),
        (43.7015, 4.55, None),
        (34.33, 2.8, (1.804, 46.58)),
        (-44.8234, 3.8, None),
        (-30.985, 0.81, (1.82, 35.43)),  # 20
        (23.6781, 3.5, (1.62651, 37.07)),
        (-156.9115, d22, None),
        (294.1591, 2.4, (1.834, 37.16)),
        (-121.9693, 11.83, None),
        (0.0, 2.85, (1.5168, 64.2)),  # 25
        (0.0, d26, None),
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
