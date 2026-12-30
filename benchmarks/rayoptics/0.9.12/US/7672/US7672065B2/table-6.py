"""Projection lens, 14 elements, 15.97 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (32.232, 1.2, 1.834),  # 1
    (15.426, 4.38, None),
    (97.82, 2.96, 1.80518),
    (-54.07, 0.2, None),
    (229.321, 1.24, 1.7725),  # 5
    (13.45, 5.24, None),
    (-24.982, 2.46, 1.80518),
    (17.389, 8.5, 1.72342),
    (-32.334, 0.2, None),
    (140.172, 4.23, 1.80518),  # 10
    (-39.457, 2.9, None),
    (-21.673, 3.46, 1.48749),
    (-18.133, 25.41, None),
    (-52.526, 7.96, 1.48749),
    (-15.651, 2.59, 1.8042),  # 15
    (25.512, 6.15, 1.62374),
    (-28.648, 0.2, None),
    (34.154, 5.96, 1.48749),
    (-32.542, 0.2, None),
    (41.205, 1.2, 1.834),  # 20
    (15.797, 7.17, 1.48749),
    (-320.015, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),
    (0.0, 3.0, 1.48745),  # 25
    (0.0, 0.6247508, None),  # 26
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
