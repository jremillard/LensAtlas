"""Zoom lens, 15 elements, 36.22 to 101.35 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d20, d28
    1: (0.82, 15.84, 9.51, 50.228757),
    2: (12.36, 8.91, 4.9, 61.657945),
    3: (22.45, 2.93, 0.8, 71.692882),
}


def rows(d6, d14, d20, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (336.568, 2.5, 1.7552),  # 1
        (51.2875, 1.5, None),
        (52.8538, 7.8, 1.6935),
        (-257.2847, 0.1, None),
        (44.5048, 4.7, 1.58913),  # 5
        (168.3003, d6, None),
        (152.7245, 1.5, 1.7725),
        (19.3909, 2.9, None),
        (46.1614, 3.5, 1.76182),
        (-34.35, 1.2, 1.7859),  # 10
        (75.0166, 1.6, None),
        (-34.7288, 1.2, 1.6935),
        (16.2332, 3.5, 1.834),
        (72.3062, d14, None),
        (32.318, 4.1, 1.5725),  # 15
        (-52.2151, 0.11, None),
        (60.1866, 2.4, 1.691),
        (-147.8576, 1.6, None),
        (-34.8713, 1.2, 1.78472),
        (1241.593, d20, None),  # 20
        (44.5951, 3.4, 1.6968),
        (-59.0046, 4.44, None),
        (-29.1382, 1.2, 1.8061),
        (42.7114, 1.8, None),
        (-124.492, 3.17, 1.6583),  # 25
        (-27.9011, 0.1, None),
        (272.8908, 2.95, 1.6583),
        (-57.0148, d28, None),  # 28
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
