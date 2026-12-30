"""Miniature camera lens, 7 elements, 5.7 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.29  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (10.63, 1.97, 1.7234),  # 1
    (37.627, 0.1, None),
    (5.73, 1.81, 1.7292),
    (2.128, 1.31, None),
    (12.54, 2.4, 1.8503),  # 5
    (194.62, 0.1, None),
    (0.0, 0.3, None),
    (-8.575, 0.7, 1.8081),
    (7.971, 2.38, 1.5952),
    (-3.9, 0.1, None),  # 10
    (-18.64, 1.05, 1.804),
    (-7.35, 0.1, None),
    (10.452, 1.19, 1.72),
    (42.934, 5.53, None),
    (0.0, 0.4, 1.5163),  # 15
    (0.0, 0.15, None),  # 16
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
