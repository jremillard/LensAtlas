"""Zoom lens, 20 elements, 81.6 to 392 mm, f/4.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d20, d26, d34
    1: (2.3136, 74.5443, 15.6961, 25.6497, 59.571645),
    2: (25.2531, 34.7297, 31.1663, 10.4793, 76.304606),
    3: (34.1938, 2.0, 29.4377, 2.0, 110.798758),
}


def rows(d6, d13, d20, d26, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (90.3626, 3.3, 1.79952),  # 1
        (64.4126, 13.7, 1.49782),
        (-323.4131, 0.2, None),
        (90.0991, 3.0, 1.84666),
        (66.7633, 6.9, 1.59319),  # 5
        (221.4083, d6, None),
        (289.4442, 2.0, 1.7725),
        (54.542, 4.4, None),
        (-85.1025, 2.0, 1.755),
        (56.3666, 5.6, 1.80809),  # 10
        (-157.5631, 1.9, None),
        (-63.3615, 2.0, 1.816),
        (-303.6297, d13, None),
        (136.055, 4.7, 1.72),
        (-119.9075, 0.2, None),  # 15
        (128.5528, 7.0, 1.603),
        (-76.6023, 2.0, 1.84666),
        (-1425.8055, 0.4, None),
        (53.8121, 5.0, 1.59319),
        (43.592, d20, None),  # 20
        (90.8618, 2.0, 1.834),
        (94.8728, 2.6, None),
        (-116.9535, 1.8, 1.7725),
        (287.3742, 3.5, 1.84666),
        (844.7596, 3.3, None),  # 25
        (0.0, d26, None),
        (33.3813, 4.9, 1.804),
        (70.0018, 13.3, None),
        (65.7975, 1.3, 1.68893),
        (18.9846, 14.0, 1.48749),  # 30
        (-54.3746, 5.2, None),
        (-30.2199, 1.5, 1.816),
        (39.6615, 4.5, 1.80518),
        (-96.7465, d34, None),  # 34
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
