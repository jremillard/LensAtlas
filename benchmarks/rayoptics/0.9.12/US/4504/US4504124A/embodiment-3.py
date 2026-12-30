"""Zoom lens, 15 elements, 36.22 to 101.35 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d20, d28
    1: (0.63, 15.2, 10.43, 49.64535),
    2: (12.09, 8.02, 6.84, 60.334074),
    3: (20.78, 1.64, 3.39, 73.069022),
}


def rows(d6, d14, d20, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (645.4805, 2.5, 1.7552),  # 1
        (54.0001, 1.5, None),
        (70.5815, 7.8, 1.6935),
        (-414.7811, 0.1, None),
        (42.9212, 5.0, 1.58913),  # 5
        (-1198.55, d6, None),
        (82.7804, 1.5, 1.7725),
        (16.734, 2.3, None),
        (21.1341, 3.5, 1.76182),
        (-209.2856, 1.2, 1.7859),  # 10
        (31.259, 2.5, None),
        (-39.856, 1.2, 1.6935),
        (14.6466, 3.5, 1.834),
        (47.9734, d14, None),
        (28.0985, 4.0, 1.62299),  # 15
        (-64.5269, 0.11, None),
        (79.5342, 3.0, 1.6968),
        (-168.8284, 0.8, None),
        (-32.9358, 1.2, 1.78472),
        (730.1423, d20, None),  # 20
        (41.1027, 3.0, 1.6968),
        (-35.0672, 3.3, None),
        (-21.6397, 1.2, 1.8061),
        (50.4233, 1.9, None),
        (-149.3446, 3.0, 1.6968),  # 25
        (-26.9313, 0.1, None),
        (-253.6552, 2.7, 1.6968),
        (-51.5888, d28, None),  # 28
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
