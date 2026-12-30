"""Zoom lens, 24 elements, 11.045 to 86.154 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26  # not given in the patent
EPD = 0.55  # no value depends on it

POSITIONS = {  # d14, d22, d25, d42
    1: (0.92779, 0.62761, 54.9373, 60.11002),
    2: (54.7708, 0.5218, 1.2002, 60.10989),
}


def rows(d14, d22, d25, d42):
    """Surfaces 1 to 42: radius (0 is flat), thickness, index."""
    return [
        (108.33298, 2.2, 1.6968),  # 1
        (39.88813, 18.58761, None),
        (-133.93909, 2.2, 1.64),
        (104.06383, 0.2, None),
        (63.58064, 5.42088, 1.7552),  # 5
        (119.05223, 6.93229, None),
        (-256.14867, 6.05204, 1.64),
        (-71.71888, 9.98259, None),
        (91.28432, 2.0, 1.84666),
        (44.16668, 0.29994, None),  # 10
        (45.30824, 10.69966, 1.64),
        (10744.5407, 0.2, None),
        (61.84505, 8.20348, 1.64),
        (-341.46622, d14, None),
        (49.105, 1.0, 1.7725),  # 15
        (18.1, 6.73, None),
        (-95.897, 5.0, 1.51118),
        (-15.39, 0.8, 1.7725),
        (107.35, 3.298, None),
        (-18.394, 0.8, 1.6968),  # 20
        (171.64, 2.74, 1.92286),
        (-42.333, d22, None),
        (-205.29, 5.8, 1.56873),
        (-20.116, 1.3, 1.80518),
        (-26.749, d25, None),  # 25
        (0.0, 1.2, None),
        (39.931, 8.64, 1.6398),
        (-46.851, 1.4, 1.7725),
        (47.16, 5.3, None),
        (309.498, 6.54, 1.48749),  # 30
        (-38.2234, 1.4, 1.8061),
        (-79.465, 0.29, None),
        (432.87, 4.43, 1.51633),
        (-89.339, 18.4, None),
        (92.898, 8.8, 1.48749),  # 35
        (-31.676, 1.5, 1.8061),
        (79.137, 0.3, None),
        (57.145, 8.69, 1.51633),
        (-46.053, 0.2, None),
        (56.224, 1.4, 1.7725),  # 40
        (26.287, 10.76, 1.51633),
        (-87.856, d42, None),  # 42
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
print(json.dumps(out))
