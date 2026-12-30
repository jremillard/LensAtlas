"""Wide projection lens with intermediate picture. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 33  # not given in the patent
EPD = 0.25  # no value depends on it

POSITIONS = {  # d27, d31, d33, d44
    1: (6.9, 20.6, 6.43, 0.7901),
    2: (7.98, 16.05, 9.91, 0.7901),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-1.21926668, 0.00050626707, 1.6103375e-05, -1.007271e-06, 1.3222393e-08, 3.4737245e-10, -1.2209684e-11, 1.2071604e-14, 4.6743246e-15, -6.0606541e-17, -5.6706833e-19, 1.7763175e-20, -5.1171832e-23, -1.6175591e-24, 1.227253e-26),
    2: (-15.999999, 0.00088072819, -0.00013897599, 2.6709176e-05, -3.5617157e-06, 3.3040648e-07, -2.1806072e-08, 1.0429808e-09, -3.6571592e-11, 9.4105102e-13, -1.7565399e-14, 2.3130647e-16, -2.0358949e-18, 1.0741641e-20, -2.5676738e-23),
    20: (-14.173453, -1.9339387e-05, 4.8772739e-05, -5.9439168e-06, 4.9262414e-07, -9.3079642e-08, 1.0360664e-08, -5.5165077e-10, 7.6986592e-12, 3.3623293e-13, 1.664854e-14, -2.9138561e-15, 1.14413e-16, -1.6755216e-18, 5.5284488e-21),
    21: (-10.9448103, -2.0392881e-05, 6.2310992e-05, -2.5909988e-06, -3.203685e-07, 2.9396419e-08, -1.5502355e-09, 8.3753978e-11, -2.7933783e-12, 1.1632538e-14, 2.1671925e-16, 1.3966919e-16, -7.0853547e-18, 1.3092978e-19, -9.2752891e-22),
}  # fmt: skip


def rows(d27, d31, d33, d44):
    """Surfaces 1 to 44: radius (0 is flat), thickness, index."""
    return [
        (-31.3204, 7.0, 1.491),  # 1
        (-69.1286, 3.4332, None),
        (61.1534, 3.5, 1.6968),
        (25.9784, 7.1074, None),
        (49.4855, 3.5, 1.91082),  # 5
        (17.5285, 9.6172, None),
        (-58.0533, 0.8009, 1.6779),
        (32.0522, 18.0476, None),
        (321.8716, 7.6651, 1.834),
        (-47.904, 1.5154, None),  # 10
        (62.7718, 1.9022, 1.89286),
        (176.5886, 25.6062, None),
        (-143.7043, 0.8, 1.71736),
        (29.863, 11.0643, 1.497),
        (-25.137, 0.2998, None),  # 15
        (68.0169, 9.648, 1.6968),
        (-27.7055, 0.8516, 1.80518),
        (33.5432, 8.3633, 1.497),
        (-58.4768, 16.8635, None),
        (-131.3795, 4.7, 1.491),  # 20
        (-65.6855, 14.3544, None),
        (225.1543, 8.0451, 1.80518),
        (-63.4897, 23.3939, None),
        (28.8232, 8.6048, 1.80518),
        (62.8979, 12.941, None),  # 25
        (-56.2359, 2.2889, 1.51742),
        (39.2703, d27, None),
        (-88.9371, 0.8, 1.51633),
        (44.2548, 3.1501, None),
        (119.6722, 4.4866, 1.804),  # 30
        (-39.0911, d31, None),
        (57.472, 3.4255, 1.59282),
        (-98.8181, d33, None),
        (27.9591, 6.3499, 1.53172),
        (17.0655, 7.5263, None),  # 35
        (-14.1708, 0.8004, 1.80518),
        (-153.6219, 3.9893, 1.59282),
        (-18.0996, 0.4698, None),
        (231.2852, 5.028, 1.497),
        (-23.8103, 13.5088, None),  # 40
        (56.5133, 4.6204, 1.92286),
        (-221.6457, 18.0, None),
        (0.0, 25.0, 1.51633),
        (0.0, d44, None),  # 44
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
