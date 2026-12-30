"""Zoom lens, 13 elements, 28.8 to 82.5 mm, f/3.6 to 4.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14, d17, d23
    1: (41.48, 4.2, 18.85, 38.767205),
    2: (14.19, 11.57, 11.49, 46.132294),
    3: (0.8, 21.55, 1.5, 56.126262),
}


def rows(d8, d14, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (333.333, 1.7, 1.7725),  # 1
        (37.379, 6.0, None),
        (374.702, 5.0, 1.80741),
        (-68.96, 0.12, None),
        (-175.441, 1.6, 1.7725),  # 5
        (35.419, 1.8, None),
        (30.978, 2.7, 1.84666),
        (42.047, d8, None),
        (36.673, 1.1, 1.834),
        (18.006, 7.8, 1.6968),  # 10
        (-35.528, 1.1, 1.75),
        (-104.959, 0.12, None),
        (31.099, 2.6, 1.618),
        (88.117, d14, None),
        (-102.718, 2.2, 1.80518),  # 15
        (-26.126, 1.0, 1.7425),
        (37.626, d17, None),
        (116.519, 5.0, 1.6405),
        (-31.574, 0.12, None),
        (134.73, 3.2, 1.67),  # 20
        (-64.837, 2.0, None),
        (-27.714, 1.4, 1.7569),
        (-831.721, d23, None),  # 23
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
