"""Projection lens, 8 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8  # not given in the patent
EPD = 0.051  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.295, 0.2, 1.8467),  # 1
    (12.291, 0.08, None),
    (1.384, 0.19, 1.6204),
    (0.492, 0.99, None),
    (-0.622, 0.16, 1.7408),  # 5
    (3.544, 0.01, None),
    (0.0, 0.18, 1.7725),
    (-0.946, 0.02, None),
    (-4.388, 0.16, 1.497),
    (-1.058, 0.02, None),  # 10
    (20.144, 0.17, 1.7292),
    (-1.363, 1.52, None),
    (-20.682, 0.18, 1.7292),
    (-2.959, 0.02, None),
    (10.344, 0.18, 1.7725),  # 15
    (-3.829, 0.05, None),
    (0.0, 0.31, 1.5163),
    (0.0, 0.05, None),  # 18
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
