"""Telephoto lens, 12 elements, 300 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (130.31, 15.76, 1.43387),  # 1
    (-493.45, 0.7, None),
    (119.76, 18.54, 1.497),
    (-453.33, 3.54, None),
    (-334.06, 5.64, 1.72047),  # 5
    (306.37, 31.83, None),
    (48.27, 6.2, 1.58913),
    (42.32, 17.37, None),
    (-223.26, 6.1, 1.80518),
    (-77.02, 2.54, 1.6134),  # 10
    (93.78, 35.8, None),
    (618.33, 5.08, 1.8061),
    (-81.1, 3.05, 1.60311),
    (83.07, 11.34, None),
    (0.0, 2.03, 1.51633),  # 15
    (0.0, 0.1, 1.4059),
    (0.0, 2.03, 1.51633),
    (0.0, 2.03, None),
    (133.15, 3.29, 1.72),
    (248.23, 3.34, None),  # 20
    (-528.04, 2.91, 1.8061),
    (-1399.05, 0.11, None),
    (91.88, 7.92, 1.57135),
    (-79.67, 2.58, 1.80518),
    (-237.78, 2.03, None),  # 25
    (0.0, 2.03, 1.51633),
    (0.0, 0.1, 1.4059),
    (0.0, 2.03, 1.51633),
    (0.0, 110.534073, None),  # 29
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
