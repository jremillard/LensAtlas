"""Zoom lens, 12 elements, 72.36 to 192.74 mm, f/3.86 to 4.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d10, d21
    1: (1.68, 26.13, 45.936367),
    2: (30.39, 15.79, 48.900793),
    3: (42.12, 2.47, 63.356362),
}


def rows(d3, d10, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (85.055, 2.75, 1.7618),  # 1
        (47.14, 11.21, 1.6223),
        (-363.21, d3, None),
        (-148.302, 1.95, 1.7725),
        (123.355, 2.75, None),  # 5
        (-65.846, 1.72, 1.7432),
        (107.711, 1.61, None),
        (57.916, 4.88, 1.80518),
        (-92.956, 1.88, 1.7725),
        (69.016, d10, None),  # 10
        (101.531, 4.62, 1.6968),
        (-108.921, 0.1, None),
        (61.034, 4.49, 1.55232),
        (404.848, 0.1, None),
        (34.416, 6.36, 1.48749),  # 15
        (-133.036, 2.2, 1.80518),
        (54.696, 28.45, None),
        (59.917, 6.15, 1.60717),
        (-51.699, 5.46, None),
        (-29.842, 1.7, 1.7725),  # 20
        (1020.391, d21, None),  # 21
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
