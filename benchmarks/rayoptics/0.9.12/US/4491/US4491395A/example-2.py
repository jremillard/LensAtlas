"""Zoom lens, 14 elements, 11.377 to 64 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.57  # no value depends on it

POSITIONS = {  # d6, d12, d14, d32
    1: (1.2, 44.63, 2.0, 9.512832),
    2: (29.814, 9.264, 8.753, 9.512553),
    3: (43.257, 2.596, 1.977, 9.512788),
}


def rows(d6, d12, d14, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (-282.196, 1.5, 1.84666),  # 1
        (77.48, 6.81, None),
        (229.782, 6.19, 1.7725),
        (-107.048, 0.15, None),
        (55.341, 8.32, 1.7725),  # 5
        (-1225.0, d6, None),
        (780.744, 1.38, 1.788),
        (18.346, 5.29, None),
        (-50.752, 1.38, 1.72916),
        (37.714, 1.5, None),  # 10
        (34.0, 3.99, 1.80518),
        (-263.618, d12, None),
        (-80.922, 1.2, 1.56873),
        (119.14, d14, None),
        (0.0, 8.0, 1.55963),  # 15
        (0.0, 3.0, None),
        (234.0, 3.7, 1.7725),
        (-51.627, 1.2, None),
        (21.054, 5.47, 1.618),
        (91.9, 0.15, None),  # 20
        (28.799, 4.87, 1.48749),
        (96.017, 1.96, None),
        (-102.539, 1.2, 1.80518),
        (60.691, 10.26, None),
        (66.762, 1.18, 1.84666),  # 25
        (13.636, 2.83, None),
        (58.0, 3.0, 1.6968),
        (-52.2, 0.1, None),
        (14.449, 5.02, 1.48749),
        (105.925, 3.33, None),  # 30
        (0.0, 5.5, 1.51633),
        (0.0, d32, None),  # 32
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
