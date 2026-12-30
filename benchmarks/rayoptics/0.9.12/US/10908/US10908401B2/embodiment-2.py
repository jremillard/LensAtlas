"""Zoom lens, 26 elements, 10.79 to 405.84 mm, f/2.05 to 3.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 0.54  # no value depends on it

POSITIONS = {  # d10, d16, d20, d23
    1: (0.99, 7.34, 130.33, 5.18),
    2: (41.76, 9.13, 82.47, 10.48),
    3: (80.71, 9.08, 36.01, 18.04),
    4: (117.69, 6.27, 3.57, 16.31),
    5: (123.57, 3.07, 15.4, 1.8),
}

ASPHERES = {  # surface: K, A4, A6, A8
    25: (-4.74407, -1.97539e-06, -1.68534e-10, -5.40411e-13),
}  # fmt: skip


def rows(d10, d16, d20, d23):
    """Surfaces 1 to 52: radius (0 is flat), thickness, index."""
    return [
        (590.424, 3.0, 1.83481),  # 1
        (150.235, 1.13, None),
        (152.134, 15.19, 1.43387),
        (-490.638, 11.26, None),
        (164.666, 9.55, 1.43387),  # 5
        (930.648, 0.2, None),
        (151.351, 12.6, 1.43387),
        (-2190.322, 0.19, None),
        (116.382, 5.44, 1.43387),
        (173.363, d10, None),  # 10
        (103.098, 1.0, 2.001),
        (23.602, 6.65, None),
        (-42.186, 0.9, 1.7725),
        (79.642, 0.52, None),
        (46.767, 3.56, 1.95906),  # 15
        (184.467, d16, None),
        (219.154, 4.47, 1.8081),
        (-45.13, 1.0, None),
        (-34.174, 1.1, 1.801),
        (-265.227, d20, None),  # 20
        (-55.168, 1.3, 1.71999),
        (71.954, 3.96, 1.84666),
        (743.24, d23, None),
        (0.0, 0.0, None),
        (184.419, 4.1, 1.60311),  # 25
        (-208.322, 0.2, None),
        (112.882, 6.02, 1.48749),
        (-100.142, 2.02, None),
        (107.999, 7.87, 1.497),
        (-56.967, 1.3, 1.84666),  # 30
        (313.988, 0.17, None),
        (170.63, 7.4, 1.51633),
        (-55.176, 3.0, None),
        (-125.241, 1.3, 1.816),
        (2174.451, 0.15, None),  # 35
        (77.244, 5.61, 1.84666),
        (-196.194, 2.67, None),
        (-1481.232, 1.3, 1.7725),
        (53.296, 50.0, None),
        (59.466, 4.85, 1.54814),  # 40
        (-93.867, 0.2, None),
        (383.506, 1.2, 1.883),
        (66.889, 4.15, 1.497),
        (-205.218, 0.1, None),
        (59.93, 5.63, 1.43875),  # 45
        (-42.533, 1.2, 1.883),
        (101.744, 1.75, None),
        (32.141, 3.81, 1.51742),
        (83.533, 3.8, None),
        (0.0, 33.0, 1.60859),  # 50
        (0.0, 13.2, 1.5168),
        (0.0, 8.9, None),  # 52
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
print(json.dumps(out))
