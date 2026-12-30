"""Zoom lens, 14 elements, 11.275 to 64.35 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.56  # no value depends on it

POSITIONS = {  # d5, d10, d15, d25
    1: (0.664, 26.005, 1.0, 11.076943),
    2: (20.758, 13.492, 7.091, 11.077072),
    3: (29.372, 0.98, 13.182, 11.076964),
}


def rows(d5, d10, d15, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (154.762, 2.15, 1.80518),  # 1
        (49.927, 10.5, 1.51633),
        (-174.969, 0.15, None),
        (46.034, 6.5, 1.6968),
        (400.457, d5, None),  # 5
        (60.091, 1.1, 1.7725),
        (16.952, 5.54, None),
        (-18.446, 1.1, 1.7725),
        (27.383, 4.0, 1.84666),
        (-111.505, d10, None),  # 10
        (209.999, 3.0, 1.7725),
        (-41.363, 0.15, None),
        (31.501, 4.2, 1.7859),
        (-62.815, 1.0, 1.84666),
        (173.867, d15, None),  # 15
        (0.0, 1.0, None),
        (14.799, 2.2, 1.6516),
        (19.175, 0.15, None),
        (9.781, 2.2, 1.60311),
        (17.041, 1.5, None),  # 20
        (51.584, 1.0, 1.84666),
        (8.196, 5.04, None),
        (31.529, 0.8, 1.60342),
        (14.583, 3.0, 1.66672),
        (-19.379, d25, None),  # 25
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
