"""Zoom lens, 18 elements, 27.27 to 158.14 mm, f/3.5 to 5.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d22, d32
    1: (0.9973, 17.9529, 5.3857, 16.2223),
    2: (21.3287, 7.4497, 2.2104, 42.3725),
    3: (49.8494, 1.4898, 0.9966, 68.8554),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    6: (0.0, 0.00020645694, 1.1133536e-05, -9.8551481e-06, 1.8325493e-06, -2.0648927e-07, 1.1961611e-08, 4.3585542e-10, -1.2564221e-10, 5.844366e-12, 3.1440881e-13, -4.4337613e-14, 1.7823159e-15, -2.5683728e-17),
    7: (0.0, 0.00021722228, 5.6892667e-06, -6.6432828e-06, 1.0830564e-06, -1.4376382e-07, 1.9373033e-08, -2.0779092e-09, 1.6102768e-10, -9.7109616e-12, 5.0888495e-13, -2.326942e-14, 7.908589e-16, -1.3702066e-17),
    14: (0.0, 2.7383011e-06, -1.2003285e-07, -7.1613485e-08, 4.7866771e-08, -1.2040299e-08, 1.6182252e-09, -1.2831347e-10, 1.1047386e-11, -1.7460898e-12, 2.0553776e-13, -1.3002413e-14, 4.0488604e-16, -4.7635459e-18),
    15: (0.0, 8.4498736e-06, -1.8903756e-06, 5.3922288e-07, -7.2789796e-08, 2.2084039e-09, 5.1984767e-10, -3.6871169e-11, -2.3769924e-12, 1.5823043e-13, 1.7117526e-14, -1.0079318e-15, -3.3778985e-17, 2.1742752e-18),
    26: (0.0, -1.6316232e-05, -2.0392103e-06, 5.0573049e-07, -6.9662086e-08, 4.6335441e-09, 1.5102016e-10, -6.0614961e-11, 4.3123332e-12, -8.7270345e-14, 1.2402659e-14, -2.4979974e-15, 1.5882642e-16, -3.3947965e-18),
    27: (0.0, 9.7614767e-06, -1.9028949e-06, 4.372509e-07, -8.1361261e-08, 1.1136256e-08, -8.8152244e-10, 1.2445456e-11, 2.6252836e-12, -2.9628136e-14, -1.4494018e-14, 5.2279038e-16, 1.8187197e-17, -9.0637881e-19),
    31: (0.0, -4.7682149e-05, -1.6469488e-06, -2.5485254e-07, 2.3501599e-07, -4.3985894e-08, 3.0183602e-09, 3.4043528e-11, -1.3817648e-11, 3.0201114e-13, 3.7899487e-14, -4.0606498e-15, 2.5042581e-16, -6.8852908e-18),
    32: (0.0, -4.6378152e-05, -3.9449178e-06, 9.1921917e-07, -5.8313375e-08, -4.0193222e-09, 6.2062123e-10, -1.7443976e-12, -1.6220335e-12, -1.1558761e-13, 1.3593337e-14, 6.1724864e-18, -2.6266586e-17, 5.3414769e-19),
}  # fmt: skip


def rows(d5, d12, d22, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (128.9392, 1.4289, 1.84666),  # 1
        (75.8357, 3.729, 1.52841),
        (579.7203, 0.1002, None),
        (70.446, 3.0496, 1.63995),
        (268.1538, d5, None),  # 5
        (-91.6351, 1.4882, 1.88202),
        (39.7641, 6.3984, None),
        (-35.5668, 0.9711, 1.6548),
        (29.232, 4.2153, 1.84666),
        (-67.5262, 5.5435, None),  # 10
        (-20.7318, 0.8791, 1.77224),
        (-39.0867, d12, None),
        (0.0, 1.4998, None),
        (30.9632, 3.721, 1.78487),
        (394.8815, 0.1002, None),  # 15
        (27.3611, 4.4143, 1.5726),
        (82.2648, 0.1145, None),
        (32.6139, 1.0024, 1.9842),
        (14.7907, 6.7826, 1.49),
        (-81939.3504, 1.6201, None),  # 20
        (-41.729, 0.8581, 1.83069),
        (92.2691, d22, None),
        (33.3917, 6.6373, 1.50349),
        (-31.5654, 0.8837, 1.94697),
        (-91.9956, 0.0998, None),  # 25
        (52.2276, 6.5463, 1.77614),
        (-33.6763, 1.306, None),
        (57.6224, 4.1762, 1.98956),
        (-94.2052, 0.9518, 1.93352),
        (21.6482, 15.6002, None),  # 30
        (-48.3506, 3.3645, 1.51633),
        (-113.3578, d32, None),  # 32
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
