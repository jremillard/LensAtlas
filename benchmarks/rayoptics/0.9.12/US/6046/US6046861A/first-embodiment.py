"""Zoom projection lens for stage lights, 13 elements, 8 to 1 zoom range. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d14, d19, d24
    1: (10.4394, 81.1022, 3.4544, 6096.0),
    2: (22.987, 32.9692, 39.0398, 6096.0),
    3: (25.9588, 5.6642, 63.373, 6096.0),
    4: (1.27, 14.605, 79.0702, 6096.0),
    5: (86.45144, 5.08, 3.46456, 6096.0),
    6: (50.9016, 5.08, 39.0271, 6096.0),
    7: (26.543, 5.08, 63.37046, 6096.0),
    8: (1.27, 5.08, 79.0702, 6096.0),
}


def rows(d12, d14, d19, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (95.8977, 14.351, 1.6204),  # 1
        (-95.8977, 14.8844, None),
        (-28.5369, 5.08, 1.62),
        (-49.95418, 17.3736, None),
        (-204.24394, 14.9352, 1.6204),  # 5
        (-53.2638, 0.508, None),
        (0.0, 5.08, 1.7174),
        (70.866, 6.731, None),
        (117.2972, 17.1958, 1.6204),
        (-117.2972, 2.1336, None),  # 10
        (68.199, 16.3322, 1.5638),
        (-303.5046, d12, None),
        (-248.5136, 3.81, 1.5488),
        (151.5364, d14, None),
        (-166.6494, 7.62, 1.6204),  # 15
        (-59.3852, 3.175, 1.5488),
        (48.26, 15.5194, None),
        (-41.9608, 3.175, 1.5481),
        (-584.2, d19, None),
        (-265.4554, 12.6746, 1.6204),  # 20
        (-93.1672, 0.5334, None),
        (282.2956, 20.32, 1.5231),
        (-133.5024, 5.588, 1.7174),
        (-327.1012, d24, None),  # 24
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
table = rows(*POSITIONS[8])
lens = build(table)
out["f_8"] = focal_length(lens)
print(json.dumps(out))
