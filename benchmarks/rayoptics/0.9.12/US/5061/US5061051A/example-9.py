"""Zoom lens, 16 elements, 8.3 to 94.08 mm, f/1.44 to 2.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.42  # no value depends on it

POSITIONS = {  # d5, d10, d13, d31
    1: (1.0, 33.3014, 2.9986, 6.617185),
    2: (22.964, 6.8767, 7.4593, 6.618394),
    3: (33.3, 3.4002, 0.5998, 6.624583),
}


def rows(d5, d10, d13, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (138.57, 1.3, 1.80518),  # 1
        (41.517, 8.0, 1.62299),
        (-131.769, 0.2, None),
        (37.273, 4.4, 1.65844),
        (124.65, d5, None),  # 5
        (56.351, 0.7, 1.7725),
        (13.185, 4.2, None),
        (-16.461, 0.65, 1.6968),
        (16.461, 2.2, 1.84666),
        (269.363, d10, None),  # 10
        (-23.237, 0.75, 1.7725),
        (160.01, 1.45, 1.84666),
        (-160.01, d13, None),
        (-769.025, 2.55, 1.58913),
        (-36.663, 0.2, None),  # 15
        (347.762, 4.3, 1.58913),
        (-28.187, 5.0, None),
        (34.057, 4.2, 1.65844),
        (-69.952, 1.5, None),
        (-31.209, 0.8, 1.84666),  # 20
        (501.526, 0.2, None),
        (20.878, 3.1, 1.48749),
        (61.252, 13.65, None),
        (57.783, 2.3, 1.48749),
        (-57.783, 0.2, None),  # 25
        (23.755, 0.7, 1.834),
        (9.886, 3.11, None),
        (12.874, 4.0, 1.58913),
        (-73.984, 4.32, None),
        (0.0, 5.1, 1.51633),  # 30
        (0.0, d31, None),  # 31
    ]


def build(table, distance=1e10, front=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_g1"] = focal_length(build(table[0:5]))
out["f_g2"] = focal_length(build(table[5:10]))
out["f_g3"] = focal_length(build(table[10:13]))
out["f_g4"] = focal_length(build(table[13:17]))
out["f_g5"] = focal_length(build(table[17:29]))
out["f_g51"] = focal_length(build(table[17:23]))
out["f_g52"] = focal_length(build(table[23:29]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
