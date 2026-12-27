"""US9448418B2/example-6: zoom lens, 12 elements, 16.54 to 47.65 mm, f/3.66 to 5.66. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d22, d24
    1: (16.54, 3.66, 0.7, 15.3, 13.14, 2.400974),
    2: (28.08, 4.54, 11.33, 7.79, 22.38, 2.399352),
    3: (47.65, 5.66, 23.73, 2.9, 33.64, 2.390188),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    6: (0.0, 7.4492437e-04, -4.9211126e-04, 1.28664e-04, -1.4318504e-05, 4.8889306e-08, 5.341809e-08, 2.8895027e-09, -7.9019687e-11, -1.9213397e-11, -1.6360946e-12, -3.3615204e-14, -3.9806794e-15, -9.1991966e-16, -7.6108531e-17, -1.6198231e-17, 5.5944131e-18, 6.4042806e-19, -6.8181013e-20),
    7: (0.0, 1.7246551e-04, -1.8650623e-04, 4.3309989e-05, -1.9258444e-06, -7.1843171e-07, 9.5043479e-09, 8.6482099e-09, 6.6012542e-10, -2.5528967e-11, -1.1352655e-11, -1.2247232e-12, -1.3084852e-14, 1.2099184e-14, 1.9903781e-15, 1.01467e-16, -1.7186752e-17, -3.0521538e-18, 2.3151638e-19),
    11: (0.0, 1.2175282e-04, -2.8127187e-05, 4.7953381e-05, -7.7133192e-06, -1.7754028e-06, 9.2529064e-07, -1.0317348e-07, 2.4407837e-09, -9.8946205e-10, 1.319888e-11, 3.1483667e-11, 3.7339371e-12, -3.3451749e-13, -7.6533568e-14, -1.5121485e-14, 2.2019003e-16, 5.9907996e-16, -4.2063568e-17),
    12: (0.0, 1.1730716e-04, 1.8116281e-04, -5.0105691e-05, 2.8908762e-05, -5.7688507e-06, 2.7114249e-07, -7.5352016e-09, 1.9724382e-08, -3.2003289e-10, -4.9611152e-10, -7.1884317e-11, 7.3144964e-12, 6.058716e-12, -8.0616185e-13, -1.7708625e-14, -1.1378451e-15, 1.3703819e-15, -8.3309469e-17),
    16: (0.0, -1.1556655e-04, 1.8030445e-04, -1.7745478e-05, 5.4873226e-07, 4.9263479e-08, 8.1453583e-10, -5.4529042e-11, -1.4184544e-11, -2.6673531e-12, -5.846451e-13, -1.1450158e-13, 1.3723646e-16, -3.2692618e-15, 1.5654725e-15, 5.4625675e-16, 8.6035671e-17, -9.2342149e-18, 8.3590777e-18),
    17: (0.0, 4.437444e-05, 1.4454044e-04, -1.7475468e-05, 1.0616632e-06, -3.6965003e-09, -3.6976883e-10, -8.5041595e-12, -2.3727146e-12, -1.0137866e-12, -3.2115813e-13, -6.6629968e-14, -2.0880463e-14, -2.0629033e-15, -1.0696992e-15, 3.0037479e-16, 1.6183307e-16, 6.5001418e-18, -3.2643844e-19),
}  # fmt: skip


def rows(d3, d9, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (52.5324, 1.36, (1.92286, 18.9)),  # 1
        (34.9993, 5.2, (1.83481, 42.73)),
        (155.991, d3, None),
        (44.3577, 1.0, (1.883, 40.76)),
        (9.703, 5.0, None),  # 5
        (-147.2748, 1.05, (1.58313, 59.46)),
        (21.7377, 0.82, None),
        (16.6255, 2.15, (1.92286, 18.9)),
        (33.771, d9, None),
        (0.0, 1.3, None),  # 10: stop
        (15.0054, 2.57, (1.80348, 40.44)),
        (158.5112, 1.1, None),
        (214748.3648, 1.51, (1.79826, 32.02)),
        (12.0001, 4.37, (1.497, 81.54)),
        (-13.0182, 2.65, None),  # 15
        (-41.5811, 1.0, (1.58313, 59.46)),
        (38.0, 4.26, None),
        (36.658, 2.9, (1.52, 62.41)),
        (-21.9682, 5.0, None),
        (-15.2743, 0.81, (1.68546, 42.57)),  # 20
        (81.871, 4.1, (1.51999, 58.79)),
        (-21.4844, d22, None),
        (0.0, 2.85, (1.5168, 64.2)),
        (0.0, d24, None),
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
