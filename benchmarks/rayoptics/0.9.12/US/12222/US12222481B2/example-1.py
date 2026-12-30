"""Projection zoom lens with an image inside, 26 elements, 1 to 2 mm, f/2.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 35
EPD = 0.05  # no value depends on it

POSITIONS = {  # d24, d32, d34, d43, d49
    1: (4.17, 11.03, 0.1, 1.4, 0.14),
    2: (3.55, 5.14, 3.02, 1.52, 3.62),
    3: (4.41, 1.29, 3.49, 0.1, 7.56),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-1.712906534, -0.02509951819645, 0.02258436836102, -0.004096320252373, -0.0004752216522031, 0.0002597946080504, -1.597189973087e-05, -6.15996081829e-06, 9.840639048696e-07, 4.435108517789e-08, -1.930483863599e-08, 5.79689149829e-10, 1.757316627263e-10, -1.292604163406e-11, -6.440870908161e-13, 8.739781649411e-14, -3.722668267112e-16, -2.082787628359e-16, 5.928701551861e-18),
    2: (-221.481746032, -0.02245277947389, 0.01241673597306, 0.0014105279797, -0.001665522743497, 0.0001715724635863, 6.676392268753e-05, -1.330846446231e-05, -1.245990859684e-06, 4.447495802803e-07, 2.894812052222e-09, -7.971322196388e-09, 2.720298518076e-10, 8.009834424488e-11, -4.630612566504e-12, -4.262215753627e-13, 3.143560736371e-14, 9.35788298613e-16, -8.0234749404e-17),
    21: (0.0, -0.001652482317395, 0.004262262390267, -0.003311474741143, 0.0007629203757756, 0.000617035274278, -0.0004258175688881, 1.77978969248e-05, 4.941300082479e-05, -9.696537862207e-06, -2.498293596301e-06, 8.351601644683e-07, 4.490316418728e-08, -3.319840215799e-08, 7.24870074076e-10, 6.475987028654e-10, -3.909579259759e-11, -5.021301271375e-12, 4.158362201971e-13),
    22: (0.0, -0.0001634619468535, 0.002407662445817, 0.000472077732714, -0.001250525443159, 0.0007067276324267, -3.593643144892e-05, -0.0001177064185369, 3.357853251978e-05, 6.267509280947e-06, -3.778376867355e-06, 8.376855331413e-08, 1.797909778427e-07, -1.991769429656e-08, -3.615061185259e-09, 6.798146764034e-10, 1.20496170662e-11, -7.438651563275e-12, 3.278064091599e-13),
}  # fmt: skip


def rows(d24, d32, d34, d43, d49):
    """Surfaces 1 to 54: radius (0 is flat), thickness, index."""
    return [
        (-7.9757, 1.3547, 1.53158),  # 1
        (-19.959, 0.1991, None),
        (16.998, 0.4181, 1.6516),
        (4.893, 1.6622, None),
        (11.642, 0.2989, 1.72916),  # 5
        (4.3701, 1.466, None),
        (149.0346, 0.2631, 1.62041),
        (5.646, 1.3883, None),
        (-7.1486, 2.1909, 1.804),
        (-9.8201, 0.0683, None),  # 10
        (23.7198, 1.6428, 1.804),
        (-15.4185, 8.0449, None),
        (-26.9833, 0.7435, 1.80809),
        (-9.8236, 2.2186, None),
        (16.3092, 2.535, 1.43875),  # 15
        (-6.3457, 0.239, 1.80518),
        (-9.7816, 0.575, None),
        (58.6136, 0.2389, 1.84666),
        (6.0897, 3.0893, 1.497),
        (-10.1069, 0.4064, None),  # 20
        (-14.0034, 1.2947, 1.51633),
        (-7.9676, 12.9665, None),
        (12.777, 2.7908, 1.804),
        (-67.9187, d24, None),
        (-12.7865, 0.7973, 1.76182),  # 25
        (19.8908, 1.7401, None),
        (-24.3688, 2.8456, 1.80518),
        (-10.1039, 0.0669, None),
        (8.8486, 2.9878, 1.804),
        (55.2923, 1.0399, None),  # 30
        (-40.0531, 0.5833, 1.58913),
        (7.7005, d32, None),
        (66.8494, 0.6165, 1.7495),
        (-17.539, d34, None),
        (0.0, 0.0398, None),  # 35
        (6.3527, 1.2626, 1.71299),
        (-9.121, 0.0433, None),
        (-8.653, 0.199, 1.72825),
        (5.3173, 1.8227, None),
        (-4.9106, 0.1993, 1.59551),  # 40
        (-28.0943, 0.0399, None),
        (23.2312, 1.2, 1.43875),
        (-6.1829, d43, None),
        (8.6535, 1.6603, 1.43875),
        (-9.6853, 1.7639, None),  # 45
        (-6.8345, 0.2591, 1.8044),
        (-229.5082, 0.1678, None),
        (92.6481, 0.8133, 1.80809),
        (-13.7749, d49, None),
        (18.1202, 1.5782, 1.89286),  # 50
        (-38.9136, 2.5297, None),
        (0.0, 4.9797, 1.51633),
        (0.0, 0.2091, 1.51633),
        (0.0, 0.0281, None),  # 54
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
print(json.dumps(out))
