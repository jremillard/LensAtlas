"""Zoom lens, 29 elements, 8.69 to 895.29 mm, f/1.76 to 4.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 30
EPD = 0.43  # no value depends on it

POSITIONS = {  # d10, d20, d22, d29
    1: (2.4775, 295.1513, 3.09, 1.9491),
    2: (181.1074, 38.9769, 9.73, 72.8536),
    3: (187.6171, 3.9195, 2.59, 108.5413),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    11: (0.0, 5.6023431e-07, 5.573726e-10, -5.9458545e-12, 3.2911833e-14, -9.8784592e-17, 1.4175173e-19, -2.4068796e-23, -1.6366837e-25, 1.3060328e-28),
    22: (0.0, 1.6745016e-07, -4.260097e-10, 1.1531254e-12, -1.7585791e-15, 1.6366241e-18, -9.2252153e-22, 2.9245702e-25, -4.1873551e-29, 8.2582942e-34),
    25: (0.0, -3.292866e-07, -6.3312762e-10, 1.8433516e-12, -3.2645155e-15, 3.6730696e-18, -2.6523443e-21, 1.1923581e-24, -3.0407546e-28, 3.3622504e-32),
}  # fmt: skip


def rows(d10, d20, d22, d29):
    """Surfaces 1 to 58: radius (0 is flat), thickness, index."""
    return [
        (2758.4371, 4.4, 1.834),  # 1
        (347.818, 2.26, None),
        (353.7539, 24.3, 1.43387),
        (-666.4931, 28.4, None),
        (418.1856, 16.38, 1.43387),  # 5
        (-1937.2403, 0.11, None),
        (230.5824, 22.02, 1.43387),
        (2488.7921, 2.11, None),
        (193.0855, 13.78, 1.43875),
        (375.229, d10, None),  # 10
        (0.0, 2.8, 1.90366),
        (87.7087, 3.6231, None),
        (-276.345, 1.7, 2.001),
        (61.6678, 6.0762, None),
        (-81.4336, 1.72, 1.90043),  # 15
        (71.578, 4.65, 1.80809),
        (-491.0384, 0.12, None),
        (197.1668, 9.69, 1.80809),
        (-36.821, 1.7, 1.816),
        (-1318.6602, d20, None),  # 20
        (228.3648, 10.2, 1.497),
        (-164.6345, d22, None),
        (92.355, 13.43, 1.437),
        (-316.4534, 0.25, None),
        (227.5428, 5.7, 1.437),  # 25
        (-613.2058, 0.12, None),
        (264.9897, 2.02, 1.8),
        (78.0, 14.27, 1.437),
        (-182.7058, d29, None),
        (0.0, 5.21, None),  # 30
        (-143.8399, 1.5, 1.7725),
        (62.175, 0.12, None),
        (45.5708, 3.99, 1.80518),
        (122.8996, 3.03, None),
        (-124.1653, 1.5, 1.48749),  # 35
        (301.7353, 6.31, None),
        (-119.7638, 1.8, 1.804),
        (79.048, 4.85, 1.80518),
        (-105.3465, 1.68, None),
        (-50.3148, 3.5, 1.883),  # 40
        (49.14, 9.79, 1.54072),
        (-49.14, 0.12, None),
        (103.1349, 14.27, 1.83481),
        (-1054.0996, 7.92, None),
        (1676.5876, 6.38, 1.72916),  # 45
        (-58.7491, 0.12, None),
        (-788.2525, 5.5, 1.95375),
        (37.8837, 1.21, None),
        (40.1643, 14.88, 1.56883),
        (-74.644, 0.15, None),  # 50
        (56.8324, 5.79, 1.48749),
        (-93.68, 3.47, 1.95375),
        (-539.4314, 0.25, None),
        (0.0, 1.0, 1.51633),
        (0.0, 0.0, None),  # 55
        (0.0, 33.0, 1.60863),
        (0.0, 13.2, 1.51633),
        (0.0, 17.3072, None),  # 58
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
