"""US9122044B2/example-4: zoom lens, 13 elements, 18.71 to 53.88 mm, f/3.66 to 5.66. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d17, d22, d26
    1: (18.71, 3.66, 0.69, 13.65, 4.51, 2.7, 2.409196),
    2: (31.75, 4.57, 12.93, 7.94, 3.44, 13.75, 2.403132),
    3: (53.88, 5.66, 23.82, 3.14, 10.66, 18.9, 2.413764),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    6: (0.0, 1.1226798e-03, -3.8564194e-04, 1.2137631e-04, -1.4289329e-05, 5.8213397e-08, 5.3737431e-08, 2.8964211e-09, -7.8898657e-11, -1.9207672e-11, -1.6351028e-12, -3.3461424e-14, -3.9545394e-15, -9.167553e-16, -7.5827104e-17, -1.6152806e-17, 5.6170925e-18, 6.4649293e-19, -6.7315781e-20),
    7: (0.0, 6.7195885e-04, -1.3185089e-04, 4.3061483e-05, -2.2295572e-06, -7.3238545e-07, 9.1424682e-09, 8.6418958e-09, 6.6011858e-10, -2.5518338e-11, -1.1351329e-11, -1.2245323e-12, -1.304535e-14, 1.2104672e-14, 1.9914221e-15, 1.0146231e-16, -1.7214886e-17, -3.0607754e-18, 2.2936106e-19),
    11: (0.0, 4.5461831e-05, -5.740702e-06, 4.5857337e-05, -7.6292304e-06, -1.772649e-06, 9.2537976e-07, -1.0316027e-07, 2.4436703e-09, -9.8892942e-10, 1.3302531e-11, 3.1500916e-11, 3.7358735e-12, -3.3455455e-13, -7.6682476e-14, -1.5182109e-14, 2.1400155e-16, 5.9772514e-16, -4.2162123e-17),
    12: (0.0, 4.9623662e-05, 2.2012486e-04, -4.5625355e-05, 2.8931764e-05, -5.7697121e-06, 2.7104865e-07, -7.5548144e-09, 1.9719516e-08, -3.2111779e-10, -4.9630894e-10, -7.1913837e-11, 7.3099972e-12, 6.0581e-12, -8.0595718e-13, -1.7616506e-14, -1.1096928e-15, 1.370033e-15, -8.3154163e-17),
    16: (0.0, 4.6038381e-04, 2.4772911e-04, -1.9987331e-05, 7.0597078e-07, 5.2978059e-08, 6.9343035e-10, -8.4468838e-11, -1.8240997e-11, -3.0868952e-12, -5.7214547e-13, -1.0429775e-13, 3.0278047e-15, -2.8819991e-15, 1.6101994e-15, 8.7033055e-16, 1.3127122e-16, -8.0137454e-18, 8.8089521e-18),
    17: (0.0, 7.065621e-04, 2.0257119e-04, -1.7151278e-05, 8.358422e-07, -9.6677392e-09, -4.1480571e-10, 1.520359e-12, -3.0816249e-13, -6.490135e-13, -2.5725504e-13, -5.9786563e-14, -1.9299356e-14, -1.9539576e-15, -1.0484936e-15, 3.2516598e-16, 1.2992905e-16, 4.7060246e-18, -3.8411509e-19),
}  # fmt: skip


def rows(d3, d9, d17, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (52.8897, 1.36, (1.92286, 18.9)),  # 1
        (36.6763, 5.85, (1.83481, 42.73)),
        (231.225, d3, None),
        (239.5412, 1.0, (1.57255, 46.66)),
        (9.4329, 5.4, None),  # 5
        (-71.061, 1.05, (1.69098, 52.95)),
        (31.9923, 0.98, None),
        (18.2993, 2.5, (1.92286, 18.9)),
        (40.0557, d9, None),
        (0.0, 1.3, None),  # 10: stop
        (14.7042, 3.17, (1.80348, 40.44)),
        (-18058.4014, 1.2, None),
        (-120.4608, 0.71, (1.78806, 29.89)),
        (12.4887, 4.0, (1.497, 81.54)),
        (-11.2086, 2.22, None),  # 15
        (-27.6939, 1.0, (1.5266, 50.01)),
        (38.0902, d17, None),
        (58.9816, 2.0, (1.83481, 42.73)),
        (-520.4819, 2.53, None),
        (-50.0, 0.81, (1.70119, 43.87)),  # 20
        (18.8358, 3.45, (1.55322, 46.62)),
        (-170.742, d22, None),
        (219.9085, 3.5, (1.82001, 46)),
        (-50.1713, 11.83, None),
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
