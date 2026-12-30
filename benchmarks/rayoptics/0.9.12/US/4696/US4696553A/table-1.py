"""Zoom lens, 14 elements, 1 to 5.83 mm, f/1.4 to 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d25
    1: (0.054, 1.999, 0.126, 1.153982),
    2: (2.055, 0.925, 1.2, 1.153698),
    3: (2.715, 0.184, 1.941, 1.151105),
}


def rows(d5, d10, d15, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (17.978, 0.19, 1.80518),  # 1
        (5.54, 0.97, 1.51633),
        (-12.95, 0.01, None),
        (3.779, 0.62, 1.6968),
        (14.16, d5, None),  # 5
        (4.58, 0.1, 1.7725),
        (1.374, 0.44, None),
        (-1.603, 0.1, 1.7725),
        (2.315, 0.26, 1.84666),
        (-10.311, d10, None),  # 10
        (52.757, 0.18, 1.7725),
        (-3.285, 0.01, None),
        (3.492, 0.35, 1.8061),
        (-2.406, 0.06, 1.84666),
        (105.844, d15, None),  # 15
        (0.0, 0.09, None),
        (1.748, 0.31, 1.6516),
        (-1.414, 0.09, 1.8061),
        (2.885, 0.01, None),
        (1.073, 0.22, 1.6968),  # 20
        (1.192, 0.13, None),
        (1.956, 0.09, 1.84666),
        (0.969, 0.31, None),
        (4.794, 0.26, 1.834),
        (-1.737, d25, None),  # 25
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
