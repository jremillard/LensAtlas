"""Projection lens, 9 elements, 71.6 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (128.592, 3.0, 1.60311),  # 1
    (45.749, 7.0, None),
    (71.25, 10.0, 1.60311),
    (6463.902, 10.0, None),
    (0.0, 18.0, 1.51633),  # 5
    (0.0, 18.0, 1.51633),
    (0.0, 5.0, None),
    (73.63, 8.25, 1.7725),
    (-163.325, 0.2, None),
    (81.054, 7.63, 1.7725),  # 10
    (-634.459, 4.31, None),
    (-169.412, 2.0, 1.80518),
    (44.566, 12.42, None),
    (-32.515, 2.0, 1.64769),
    (311.588, 6.28, None),  # 15
    (-69.886, 8.31, 1.7725),
    (-36.806, 0.2, None),
    (-3524.918, 4.21, 1.7725),
    (-189.899, 0.2, None),
    (83.234, 10.11, 1.7725),  # 20
    (-306.672, 4.99, None),
    (0.0, 56.0, 1.51633),
    (0.0, 1.954666, None),  # 23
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
