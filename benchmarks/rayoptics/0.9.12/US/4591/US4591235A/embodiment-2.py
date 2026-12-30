"""Zoom lens, 15 elements, 28.8 to 82.5 mm, f/3.6 to 4.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14, d19, d25
    1: (46.0, 3.7, 13.73, 43.792722),
    2: (16.08, 9.33, 8.1, 49.407752),
    3: (1.2, 16.73, 0.7, 56.824384),
}


def rows(d8, d14, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (250.0, 1.7, 1.6968),  # 1
        (33.933, 7.0, None),
        (502.974, 5.5, 1.7106),
        (-59.941, 0.1, None),
        (-93.188, 1.5, 1.6968),  # 5
        (39.682, 0.1, None),
        (31.455, 3.3, 1.80518),
        (46.417, d8, None),
        (41.504, 1.0, 1.8075),
        (17.645, 7.0, 1.72),  # 10
        (-30.307, 1.5, 1.80518),
        (-88.826, 0.15, None),
        (31.188, 3.0, 1.64),
        (120.353, d14, None),
        (-121.072, 3.5, 1.84666),  # 15
        (-21.648, 1.3, 1.7725),
        (30.431, 2.0, None),
        (-37.636, 1.0, 1.7725),
        (-59.214, d19, None),
        (-205.345, 2.5, 1.7725),  # 20
        (-34.24, 0.1, None),
        (147.228, 1.3, 1.65446),
        (26.877, 10.0, 1.6583),
        (-18.696, 1.2, 1.805),
        (-118.697, d25, None),  # 25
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
