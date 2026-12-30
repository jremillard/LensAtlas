"""Zoom lens, 23 elements, 8.285 to 176.465 mm, f/1.86 to 2.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 0.41  # no value depends on it

POSITIONS = {  # d12, d19, d22, d25, d31
    1: (1.0, 3.31, 63.825, 10.907, 35.551),
    2: (45.902, 5.383, 6.492, 15.153, 41.663),
    3: (61.224, 1.41, 5.425, 1.052, 45.482),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-0.01357009, -1.246264e-07, 2.0237162e-10, -6.6893219e-13, 1.1791466e-15, -1.2683621e-18, 8.5755859e-22, -3.5569939e-25, 8.2700693e-29, -8.252357e-33),
    10: (0.0, -1.2850634e-07, 1.7897543e-10, -6.3703904e-13, 1.2212342e-15, -1.4488137e-18, 1.0949325e-21, -5.1382379e-25, 1.3659907e-28, -1.5726111e-32),
    13: (0.0, 7.6697877e-07, -2.156848e-08, 3.3132934e-10, -3.7535766e-12, 3.930769e-14, -3.3973656e-16, 1.8579245e-18, -5.3987218e-21, 6.3159012e-24),
}  # fmt: skip


def rows(d12, d19, d22, d25, d31):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (-236.10534, 2.4, 1.8061),  # 1
        (157.43462, 2.845, None),
        (192.16845, 13.024, 1.437),
        (-168.42983, 0.12, None),
        (248.5538, 7.694, 1.43387),  # 5
        (-416.66275, 10.5, None),
        (256.448, 6.805, 1.43387),
        (-501.39871, 0.12, None),
        (150.67609, 9.591, 1.53775),
        (-756.19829, 0.8, None),  # 10
        (72.94991, 5.28, 1.7725),
        (130.88458, d12, None),
        (121.80578, 1.06, 2.00069),
        (20.15463, 4.651, None),
        (-84.56608, 0.9, 1.90043),  # 15
        (63.94706, 1.481, None),
        (-180.64142, 5.968, 1.89286),
        (-16.122, 0.9, 1.90043),
        (130.38394, d19, None),
        (61.96315, 4.562, 1.673),  # 20
        (-33.402, 0.9, 1.883),
        (-63.3171, d22, None),
        (-30.60474, 0.91, 1.757),
        (51.152, 2.739, 1.89286),
        (-233.01948, d25, None),  # 25
        (0.0, 2.0, None),
        (-268.65624, 4.609, 1.883),
        (-49.51807, 0.12, None),
        (74.94268, 6.256, 1.56384),
        (-37.601, 1.0, 1.95375),  # 30
        (-152.40146, d31, None),
        (212.20151, 5.724, 1.56883),
        (-51.95699, 2.0, None),
        (45.56887, 5.283, 1.48749),
        (-71.577, 1.0, 1.95375),  # 35
        (56.80284, 1.585, None),
        (89.02575, 5.94, 1.48749),
        (-30.057, 1.0, 1.95375),
        (-75.52274, 3.238, None),
        (75.905, 4.006, 1.62004),  # 40
        (-75.905, 0.3, None),
        (0.0, 1.32, 1.51633),
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),
        (0.0, 10.809, None),  # 45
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
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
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
