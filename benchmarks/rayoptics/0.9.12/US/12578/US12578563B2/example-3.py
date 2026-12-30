"""Zoom lens, 27 elements, 103 to 388 mm, f/4.62 to 5.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d17, d25, d37, d40, d44
    1: (1.5, 1.5, 44.06594, 4.73843, 2.41181, 5.52851, 30.27159),
    2: (36.73173, 17.74391, 24.88658, 3.68455, 4.74774, 3.22742, 34.22471),
    3: (53.24263, 26.98619, 1.5, 7.9723, 3.02499, 5.84898, 43.1858),
}


def rows(d4, d9, d17, d25, d37, d40, d44):
    """Surfaces 1 to 48: radius (0 is flat), thickness, index."""
    return [
        (326.0239, 3.6, 1.48749),  # 1
        (-2531.7885, 0.15, None),
        (103.1604, 6.9, 1.43385),
        (771.4796, d4, None),
        (128.0909, 3.8, 1.66382),  # 5
        (-4641.4566, 1.9, 1.79504),
        (47.6457, 0.2, None),
        (46.7899, 7.8, 1.43385),
        (-598.3072, d9, None),
        (53.8787, 5.9, 1.738),  # 10
        (-85.7204, 1.3, 1.49782),
        (42.8717, 4.324, None),
        (-128.8594, 1.2, 1.76385),
        (55.5681, 2.2, 1.92286),
        (101.6127, 3.498, None),  # 15
        (-60.453, 1.2, 1.76385),
        (215.6397, d17, None),
        (142.741, 2.6, 1.66382),
        (-420.7645, 0.15, None),
        (53.8491, 5.2, 1.43385),  # 20
        (-109.335, 0.15, None),
        (46.0378, 7.2, 1.49782),
        (-49.5283, 1.2, 1.95),
        (463.7918, 2.212, None),
        (0.0, d25, None),  # 25
        (-651.788, 1.2, 1.66382),
        (126.9388, 1.737, None),
        (-1374.5057, 4.2, 1.74077),
        (-31.3985, 1.2, 1.49782),
        (-199.4701, 0.2, None),  # 30
        (116.4253, 1.2, 1.84666),
        (34.947, 2.807, None),
        (59.8644, 4.8, 1.63854),
        (-38.6623, 1.1, 1.90366),
        (-92.8568, 1.0, None),  # 35
        (38.1635, 2.889, 1.738),
        (76.6911, d37, None),
        (114.5396, 3.414, 1.85026),
        (-68.819, 1.1, 1.76385),
        (33.9421, d40, None),  # 40
        (103.0093, 3.927, 1.56732),
        (-55.6727, 4.27, None),
        (-44.6064, 1.1, 1.76385),
        (86.11, d44, None),
        (81.9535, 6.6, 1.54814),  # 45
        (-63.9939, 0.2, None),
        (-85.5518, 1.4, 1.63854),
        (200.0, 33.0, None),  # 48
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
