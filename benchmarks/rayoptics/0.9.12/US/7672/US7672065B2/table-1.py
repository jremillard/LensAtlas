"""Projection lens, 13 elements, 16.01 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (26.626, 1.26, 1.834),  # 1
    (14.328, 5.49, None),
    (-3101.631, 2.72, 1.80518),
    (-39.554, 0.1, None),
    (-151.432, 1.2, 1.7725),  # 5
    (16.692, 4.78, None),
    (-30.843, 1.98, 1.80518),
    (25.148, 6.9, 1.62004),
    (-28.414, 0.2, None),
    (374.69, 3.7, 1.80518),  # 10
    (-41.814, 3.31, None),
    (-19.502, 3.45, 1.497),
    (-17.172, 38.25, None),
    (-97.056, 3.77, 1.497),
    (-20.546, 2.34, None),  # 15
    (-17.176, 1.42, 1.7725),
    (-34.956, 0.22, None),
    (108.474, 5.11, 1.497),
    (-25.737, 0.2, None),
    (36.34, 1.2, 1.834),  # 20
    (16.707, 7.01, 1.48749),
    (-499.119, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),
    (0.0, 3.0, 1.48745),  # 25
    (0.0, 0.6280478, None),  # 26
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
