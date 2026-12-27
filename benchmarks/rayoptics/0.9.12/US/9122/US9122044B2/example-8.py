"""US9122044B2/example-8: zoom lens, 13 elements, 16.57 to 47.73 mm, f/3.64 to 5.65. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d24, d26
    1: (16.57, 3.64, 0.7, 15.24, 12.8, 2.262804),
    2: (28.13, 4.54, 11.51, 7.79, 22.0, 2.263931),
    3: (47.73, 5.65, 23.8, 2.9, 33.29, 2.25063),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    6: (0.0, 7.2452752e-04, -4.8873191e-04, 1.2862581e-04, -1.4324746e-05, 4.8784457e-08, 5.341751e-08, 2.8895148e-09, -7.9019329e-11, -1.9213403e-11, -1.6360962e-12, -3.3615399e-14, -3.9807076e-15, -9.1993645e-16, -7.6107784e-17, -1.6198421e-17, 5.5943509e-18, 6.4042315e-19, -6.8180635e-20),
    7: (0.0, 1.5366035e-04, -1.8088152e-04, 4.3214309e-05, -1.9266272e-06, -7.1846652e-07, 9.5030085e-09, 8.6481764e-09, 6.6012467e-10, -2.5528997e-11, -1.1352658e-11, -1.2247229e-12, -1.3084827e-14, 1.2099197e-14, 1.9903804e-15, 1.0146787e-16, -1.7186665e-17, -3.0521643e-18, 2.3150986e-19),
    11: (0.0, 1.2494728e-04, -2.5527208e-05, 4.7890512e-05, -7.7172427e-06, -1.7754876e-06, 9.2528931e-07, -1.031735e-07, 2.4407827e-09, -9.8946242e-10, 1.3198785e-11, 3.1483643e-11, 3.7339326e-12, -3.3451804e-13, -7.6533893e-14, -1.5121567e-14, 2.2017973e-16, 5.990748e-16, -4.2063456e-17),
    12: (0.0, 1.2074581e-04, 1.8003536e-04, -5.00677e-05, 2.8911987e-05, -5.7687809e-06, 2.7114351e-07, -7.5351942e-09, 1.9724383e-08, -3.2003291e-10, -4.9611147e-10, -7.1884318e-11, 7.3144966e-12, 6.0587177e-12, -8.0616146e-13, -1.7708523e-14, -1.1378361e-15, 1.3703716e-15, -8.3309631e-17),
    16: (0.0, -1.3186641e-04, 1.8548474e-04, -1.7810601e-05, 5.447416e-07, 4.9197805e-08, 8.1374396e-10, -5.4563762e-11, -1.4191267e-11, -2.6684659e-12, -5.8478515e-13, -1.1453763e-13, 1.5339778e-16, -3.283744e-15, 1.5656868e-15, 5.4728767e-16, 8.6070468e-17, -9.216128e-18, 8.3521807e-18),
    17: (0.0, 3.0903026e-05, 1.4666171e-04, -1.7299739e-05, 1.0676434e-06, -3.5986383e-09, -3.6845195e-10, -8.4476164e-12, -2.3626347e-12, -1.0118215e-12, -3.2081904e-13, -6.6576198e-14, -2.0867114e-14, -2.0580491e-15, -1.0693552e-15, 3.0115515e-16, 1.6181232e-16, 6.4868708e-18, -3.2698848e-19),
}  # fmt: skip


def rows(d3, d9, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (52.0149, 1.36, (1.92286, 18.9)),  # 1
        (34.9996, 5.2, (1.83481, 42.73)),
        (151.8386, d3, None),
        (43.7604, 1.0, (1.883, 40.76)),
        (9.6365, 4.7, None),  # 5
        (-209.1411, 1.05, (1.58313, 59.46)),
        (20.5152, 0.88, None),
        (15.926, 2.15, (1.92286, 18.9)),
        (31.3336, d9, None),
        (0.0, 1.3, None),  # 10: stop
        (15.1709, 2.46, (1.80348, 40.44)),
        (128.7404, 1.64, None),
        (-214748.3648, 0.71, (1.77995, 31.48)),
        (12.184, 4.0, (1.497, 81.54)),
        (-13.3402, 2.2, None),  # 15
        (-44.3976, 1.0, (1.58313, 59.46)),
        (39.0313, 4.02, None),
        (37.8359, 2.9, (1.53965, 60.82)),
        (-21.6162, 5.0, None),
        (-15.1175, 0.81, (1.7161, 43.55)),  # 20
        (75.007, 4.1, (1.52, 58.56)),
        (-20.6436, 0.2, None),
        (-94.8063, 2.0, (1.51999, 56.21)),
        (-83.5125, d24, None),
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
