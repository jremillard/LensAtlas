"""Zoom lens, 18 elements, 28.53 to 192.46 mm, f/3.5 to 5.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d22, d32
    1: (0.994, 19.2782, 5.5083, 17.3235),
    2: (26.9753, 8.4771, 2.2657, 43.3374),
    3: (54.4024, 1.4872, 0.9998, 73.2919),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    6: (0.0, 0.0002458935, -2.451351e-06, -3.6922105e-06, 4.3236972e-08, 6.246088e-08, -5.7534252e-09, 1.846087e-10, -2.3491868e-11, 3.523218e-12, -1.5499269e-13, -3.7225619e-15, 4.574289e-16, -9.5025188e-18),
    7: (0.0, 0.00024350307, 3.6544495e-06, -5.3938036e-06, 3.9191979e-07, 1.1357783e-08, -7.8583864e-10, -2.0813309e-10, 2.0778393e-11, -4.726139e-13, -1.7869498e-13, 3.35801e-14, -2.3269081e-15, 5.7012314e-17),
    14: (0.0, 5.5712322e-07, 8.0335468e-08, 1.9158322e-07, -2.7010346e-08, -2.7244082e-09, 4.7842471e-10, 4.8790774e-11, -9.2415441e-12, 3.2659693e-14, 4.4929083e-14, -8.2525714e-16, -1.2331717e-16, 4.4807943e-18),
    15: (0.0, 6.4337565e-06, -1.0842651e-06, 3.305938e-07, -6.451778e-08, 3.2875282e-08, -1.3371233e-08, 2.9755526e-09, -3.9657778e-10, 3.3764626e-11, -1.8857632e-12, 6.8494956e-14, -1.5123928e-15, 1.5886399e-17),
    26: (0.0, -1.9490732e-05, -3.5575686e-07, 2.9061581e-07, -5.357239e-08, 3.3482667e-09, -1.6486957e-11, 2.8507031e-11, -7.7225782e-12, 5.6556435e-13, 9.3127657e-15, -3.6596332e-15, 2.0422965e-16, -3.9317101e-18),
    27: (0.0, 8.8404673e-06, -1.0526549e-06, 1.9036179e-07, -9.7785111e-09, -1.0469664e-09, 1.0152556e-11, 1.9256934e-11, -1.3094559e-12, -1.7416538e-14, 3.7829161e-15, -2.0679251e-16, 1.5366434e-17, -5.2727592e-19),
    31: (0.0, -3.6889097e-05, -6.0497515e-06, 1.1463129e-06, -7.6210504e-08, -3.0371168e-09, 9.5225976e-10, -1.6723948e-10, 1.4828393e-11, 1.1936109e-12, -3.3874214e-13, 2.4596591e-14, -6.9688623e-16, 5.0456996e-18),
    32: (0.0, -4.5124313e-05, -3.7222445e-06, 8.5350455e-07, -5.2729281e-08, -5.5039115e-09, 8.1518507e-10, -1.0106683e-11, -2.3121063e-12, 7.361427e-14, -6.3349472e-15, 1.0356282e-15, -4.9353887e-17, 6.6359189e-19),
}  # fmt: skip


def rows(d5, d12, d22, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (120.8544, 1.4084, 1.84666),  # 1
        (78.772, 4.0098, 1.52841),
        (1178.9254, 0.0999, None),
        (69.8826, 3.5357, 1.52841),
        (274.9872, d5, None),  # 5
        (-79.1876, 1.3146, 1.854),
        (44.8021, 5.6689, None),
        (-41.0337, 1.0886, 1.66304),
        (27.8964, 4.2081, 1.84666),
        (-73.611, 4.7367, None),  # 10
        (-20.8709, 0.8672, 1.76352),
        (-44.9746, d12, None),
        (0.0, 1.5001, None),
        (31.3766, 3.5544, 1.77533),
        (439.3222, 0.418, None),  # 15
        (27.7954, 3.2273, 1.55032),
        (85.6611, 1.0081, None),
        (32.7718, 0.8482, 1.97387),
        (15.2287, 5.9718, 1.48999),
        (4836.1549, 1.4183, None),  # 20
        (-43.3262, 0.8631, 1.83806),
        (91.5792, d22, None),
        (33.9611, 6.2775, 1.497),
        (-31.5544, 0.8444, 1.96003),
        (-94.7461, 0.0998, None),  # 25
        (51.2884, 6.3571, 1.78124),
        (-33.1512, 2.4529, None),
        (58.227, 3.5591, 1.97735),
        (-108.9392, 0.8509, 1.91163),
        (20.9832, 15.6002, None),  # 30
        (-49.8976, 3.1649, 1.51001),
        (-131.3096, d32, None),  # 32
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
