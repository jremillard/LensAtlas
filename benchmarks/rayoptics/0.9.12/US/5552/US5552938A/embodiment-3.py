"""Projection lens, 9 elements, 62.7 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-101.066, 3.0, 1.60311),  # 1
    (63.974, 6.0, None),
    (85.747, 11.25, 1.60311),
    (-85.748, 35.0, None),
    (0.0, 15.0, None),  # 5
    (59.414, 8.25, 1.7859),
    (1409.977, 0.2, None),
    (85.758, 6.65, 1.71299),
    (2093.315, 8.22, None),
    (-229.344, 2.0, 1.80518),  # 10
    (42.141, 12.31, None),
    (-27.829, 2.0, 1.69895),
    (-514.065, 1.19, None),
    (-167.773, 11.4, 1.7725),
    (-38.48, 0.2, None),  # 15
    (5258.723, 7.55, 1.7725),
    (-89.605, 0.2, None),
    (92.583, 7.9, 1.7725),
    (0.0, 5.1, None),
    (0.0, 59.2, 1.51633),  # 20
    (0.0, 0.018243, None),  # 21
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
