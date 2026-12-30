"""Wide projection lens with intermediate picture. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 33  # not given in the patent
EPD = 0.39  # no value depends on it

POSITIONS = {  # d31, d33, d39, d43
    1: (7.16, 7.85, 38.19, 0.0414),
    2: (2.05, 9.76, 41.39, 0.0414),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-0.83948262, -0.000277121, 0.00012951561, -5.2349205e-06, -5.2693892e-08, 9.2071627e-09, -1.4804846e-10, -6.3934926e-12, 2.3349135e-13, 8.578378e-16, -1.4005856e-16, 1.183149e-18, 3.908964e-20, -6.7583934e-22, -3.7831167e-24, 1.428154e-25, -3.5018362e-28, -1.1022835e-29, 7.0501919e-32),
    2: (-0.23367748, 1.407384e-05, 5.3218626e-05, 5.2044925e-07, -1.8464135e-07, 2.990895e-09, 2.124754e-10, -5.8128018e-12, -1.4247117e-13, 5.8089986e-15, 3.6696356e-17, -3.0504789e-18, 4.7306134e-21, 9.1173106e-22, -5.6683505e-24, -1.4039867e-25, 1.2737026e-27, 8.9976267e-30, -9.9427321e-32),
    21: (0.0, -0.00021260454, 5.084295e-05, -2.1974764e-06, -3.1871849e-07, 4.4902416e-08, -1.2980867e-09, -9.2553954e-11, 5.2507127e-12, 1.301109e-13, -1.1750403e-14, -4.5321796e-17, 1.3248149e-17, -4.1056393e-20, -8.4655075e-21, 4.3241068e-23, 2.8477779e-24, -9.756071e-27, -4.2342157e-28),
    22: (0.0, -0.0001351415, 4.533862e-05, -1.9554626e-06, -8.6957295e-08, 1.6554504e-08, -4.2915656e-10, -3.9656921e-11, 1.9963634e-12, 4.4693615e-14, -3.6675836e-15, -2.0061572e-17, 3.6349688e-18, -2.9506406e-21, -2.0414796e-21, 5.3716537e-24, 6.1481907e-25, -1.2312071e-27, -7.779382e-29),
}  # fmt: skip


def rows(d31, d33, d39, d43):
    """Surfaces 1 to 43: radius (0 is flat), thickness, index."""
    return [
        (-25.0155, 5.9701, 1.53097),  # 1
        (-53.6066, 9.1218, None),
        (105.6177, 2.0007, 1.883),
        (28.2469, 8.6422, None),
        (51.139, 1.501, 1.804),  # 5
        (24.0082, 22.915, None),
        (-35.4648, 3.0841, 1.8061),
        (-31.6347, 5.1889, None),
        (-28.2604, 8.1403, 1.72916),
        (-45.2413, 8.0159, None),  # 10
        (-34.7572, 4.7453, 1.618),
        (-31.3637, 0.4991, None),
        (184.125, 5.0636, 1.80809),
        (-216.88, 57.1212, None),
        (68.6533, 12.4922, 1.497),  # 15
        (-122.2353, 11.2903, None),
        (70.6152, 13.8723, 1.60311),
        (-54.6799, 1.4006, 1.84666),
        (38.5671, 13.803, 1.497),
        (-134.8793, 17.593, None),  # 20
        (-72.962, 8.0041, 1.51633),
        (-50.3007, 30.382, None),
        (449.817, 9.8601, 1.86966),
        (-128.0946, 123.2705, None),
        (274.7551, 12.6576, 1.7725),  # 25
        (-113.5453, 10.0097, None),
        (-61.0427, 12.0155, 1.5927),
        (362.3209, 17.0005, 1.755),
        (-80.1649, 73.7045, None),
        (-53.7827, 3.3712, 1.8515),  # 30
        (-116.6975, d31, None),
        (161.9792, 9.9998, 1.55032),
        (-90.2251, d33, None),
        (-50.8432, 1.0016, 1.883),
        (91.0694, 0.0794, None),  # 35
        (94.9209, 6.8813, 1.52841),
        (-63.5831, 0.2714, None),
        (109.5798, 9.1918, 1.497),
        (-61.8701, d39, None),
        (64.7913, 7.0, 1.76182),  # 40
        (-1837.8716, 21.0, None),
        (0.0, 42.8, 1.51633),
        (0.0, d43, None),  # 43
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
print(json.dumps(out))
