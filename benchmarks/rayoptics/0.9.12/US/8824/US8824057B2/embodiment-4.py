"""Zoom lens, 22 elements, 51.521 to 145.436 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d10, d15, d20, d39, d41
    1: (2.070864, 8.075305, 15.237417, 19.027614, 29.689801, 1.049759),
    2: (14.818007, 7.076406, 11.859299, 10.657488, 29.689799, 0.956677),
    3: (27.565152, 5.704144, 2.109936, 9.031968, 29.6898, 0.99026),
}


def rows(d7, d10, d15, d20, d39, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (136.212, 1.78, 1.71736),  # 1
        (60.789, 6.9, 1.497),
        (464.49, 0.1, None),
        (71.523, 6.2, 1.497),
        (705.927, 0.1, None),  # 5
        (68.308, 6.04, 1.497),
        (658.7, d7, None),
        (1000.0, 4.63, 1.90366),
        (-45.118, 0.8, 1.7433),
        (33.471, d10, None),  # 10
        (-190.212, 0.82, 1.7725),
        (26.294, 4.12, 1.84666),
        (268.879, 2.938, None),
        (-28.447, 0.8, 1.7725),
        (597.59, d15, None),  # 15
        (3567.572, 3.3, 1.7725),
        (-64.566, 0.1, None),
        (195.534, 5.32, 1.63854),
        (-31.681, 0.82, 1.84666),
        (-86.604, d20, None),  # 20
        (0.0, 1.4, None),
        (37.463, 4.53, 1.497),
        (377.107, 0.1, None),
        (51.787, 3.5, 1.7725),
        (107.459, 12.065, None),  # 25
        (119.535, 4.05, 1.80518),
        (-44.955, 0.8, 1.6398),
        (52.821, 2.983, None),
        (-131.204, 0.8, 1.70154),
        (33.252, 2.408, None),  # 30
        (61.528, 3.01, 1.54814),
        (-80.079, 0.1, None),
        (63.957, 6.08, 1.497),
        (-20.518, 0.8, 1.84666),
        (-500.0, 6.418, None),  # 35
        (49.316, 4.36, 1.84666),
        (-71.078, 0.647, None),
        (-50.669, 1.28, 1.7725),
        (500.0, d39, None),
        (0.0, 2.8, 1.5168),  # 40
        (0.0, d41, None),  # 41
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
