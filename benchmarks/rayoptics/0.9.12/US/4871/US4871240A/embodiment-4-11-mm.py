"""Zoom lens, 17 elements, 11.272 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.56  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (110.124, 2.64, 1.80518),  # 1
    (48.003, 9.91, 1.51633),
    (-156.161, 0.15, None),
    (44.569, 6.7, 1.60311),
    (278.099, 1.05, None),  # 5
    (359.238, 1.25, 1.7725),
    (19.227, 5.12, None),
    (-24.902, 1.1, 1.6968),
    (20.535, 3.23, 1.84666),
    (596.677, 33.85, None),  # 10
    (-153.402, 1.65, 1.4059),
    (0.0, 1.3, 1.72),
    (89.127, 1.84, None),
    (0.0, 1.0, None),
    (100.795, 3.05, 1.6968),  # 15
    (-65.273, 0.1, None),
    (36.874, 3.9, 1.6968),
    (-87.762, 1.65, None),
    (-35.086, 2.62, 1.84666),
    (-111.432, 0.1, None),  # 20
    (124.614, 4.32, 1.62299),
    (-56.676, 19.22, None),
    (13.35, 3.6, 1.509),
    (0.0, 2.57, 1.84666),
    (10.8, 2.37, None),  # 25
    (-2269.745, 2.55, 1.53172),
    (-41.029, 0.1, None),
    (12.531, 5.84, 1.64328),
    (-254.122, 3.29, None),
    (0.0, 6.0, 1.51633),  # 30
    (0.0, -0.005395404, None),  # 31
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
