"""Zoom lens, 12 elements, 12 to 72 mm, f/1.2 to 1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.62  # no value depends on it

POSITIONS = {  # d6, d11, d18, d23, d27
    1: (1.0, 35.388, 23.161, 3.307, 6.789244),
    2: (20.896, 15.492, 20.053, 6.415, 6.789543),
    3: (35.388, 1.0, 23.468, 3.0, 6.789469),
}


def rows(d6, d11, d18, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (239.9118, 1.5, 1.80518),  # 1
        (59.3936, 0.1, None),
        (60.8202, 7.2, 1.60311),
        (-142.9706, 0.15, None),
        (41.774, 4.5, 1.72),  # 5
        (109.6368, d6, None),
        (51.6613, 1.0, 1.834),
        (16.584, 6.9, None),
        (-21.2063, 1.0, 1.6779),
        (25.547, 3.9, 1.84666),  # 10
        (-148.7898, d11, None),
        (134.93, 2.9, 1.80518),
        (-78.1776, 1.0, None),
        (0.0, 3.0, None),
        (51.7843, 3.3, 1.7725),  # 15
        (-156.2525, 1.3, None),
        (-44.4456, 1.2, 1.84666),
        (115.7071, d18, None),
        (294.2054, 4.1, 1.7725),
        (-41.9683, 0.15, None),  # 20
        (33.0844, 7.6, 1.6968),
        (-30.5175, 1.2, 1.84666),
        (425.6829, d23, None),
        (0.0, 14.0, 1.51633),
        (0.0, 1.0, None),  # 25
        (0.0, 6.0, 1.51633),
        (0.0, d27, None),  # 27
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
