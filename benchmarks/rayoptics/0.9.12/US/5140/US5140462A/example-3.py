"""Telephoto lens, 15 elements, 300 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (101.64, 19.43, 1.43387),  # 1
    (-509.25, 1.23, None),
    (91.48, 19.13, 1.497),
    (-261.73, 0.05, None),
    (-261.27, 5.63, 1.7725),  # 5
    (289.64, 0.51, None),
    (56.21, 6.14, 1.56873),
    (44.83, 45.4, None),
    (-217.18, 6.14, 1.80518),
    (-67.33, 2.56, 1.6134),  # 10
    (73.09, 31.68, None),
    (-705.27, 5.83, 1.62374),
    (-54.07, 1.84, 1.804),
    (453.26, 1.53, None),
    (0.0, 1.02, 1.51633),  # 15
    (86.943, 0.01, 1.4059),
    (86.943, 3.58, 1.51633),
    (0.0, 2.35, None),
    (172.81, 4.3, 1.497),
    (-91.97, 1.53, None),  # 20
    (-51.59, 2.05, 1.92286),
    (-685.33, 17.07, None),
    (-218.21, 5.11, 1.72342),
    (-57.44, 0.1, None),
    (242.37, 5.83, 1.80518),  # 25
    (-316.54, 117.562914, None),  # 26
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
