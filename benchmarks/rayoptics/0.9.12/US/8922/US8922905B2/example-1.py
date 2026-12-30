"""Zoom projection lens, 18 elements, 10 to 20.1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25
EPD = 0.5  # no value depends on it

POSITIONS = {  # d8, d14, d18, d20, d40
    1: (2.2567, 22.1899, 1.2207, 0.4808, 0.000135),
    2: (7.5679, 15.734, 0.439, 2.4074, -0.024432),
    3: (10.2696, 11.5375, 0.24, 4.1011, -0.060404),
}


def rows(d8, d14, d18, d20, d40):
    """Surfaces 1 to 40: radius (0 is flat), thickness, index."""
    return [
        (408.7408, 0.6748, 1.7552),  # 1
        (22.7534, 2.8455, None),
        (27.1751, 2.3217, 1.618),
        (0.0, 0.9785, None),
        (36.9152, 1.2372, 1.60311),  # 5
        (82.2389, 0.1109, None),
        (43.7245, 1.9393, 1.60738),
        (-121.3167, d8, None),
        (25.8248, 1.6067, 1.62041),
        (10.6271, 1.9377, None),  # 10
        (-26.2435, 0.5013, 1.6516),
        (11.7689, 0.58, None),
        (12.9717, 1.0058, 1.80518),
        (29.6117, d14, None),
        (27.8132, 0.4161, 1.80518),  # 15
        (16.5256, 0.6989, None),
        (52.8765, 1.1215, 1.7995),
        (-52.8765, d18, None),
        (14.0579, 2.3796, 1.497),
        (-29.3559, d20, None),  # 20
        (-69.1558, 0.3374, 1.51742),
        (9.4567, 0.384, None),
        (8.8065, 1.2774, 1.738),
        (20.4635, 0.5093, None),
        (0.0, 9.724, None),  # 25
        (-10.025, 0.2571, 1.51742),
        (11.6643, 0.5993, None),
        (0.0, 2.6463, 1.497),
        (-5.5431, 0.0562, None),
        (-5.4013, 0.3374, 1.61772),  # 30
        (-18.0578, 0.0643, None),
        (55.6278, 0.3567, 1.738),
        (12.8775, 0.0096, None),
        (13.0141, 2.2012, 1.497),
        (-15.4118, 0.1735, None),  # 35
        (18.1194, 2.3661, 1.497),
        (-13.3639, 3.5174, None),
        (0.0, 18.7185, 1.51633),
        (0.0, 0.482, 1.50847),
        (0.0, d40, None),  # 40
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
