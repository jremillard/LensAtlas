"""Telephoto lens, 12 elements, 300 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (100.045, 17.9, 1.43387),  # 1
    (-808.652, 1.23, None),
    (108.837, 16.37, 1.497),
    (-382.854, 2.74, None),
    (-306.302, 5.63, 1.8061),  # 5
    (360.823, 12.77, None),
    (53.207, 6.14, 1.58913),
    (42.716, 34.49, None),
    (-241.544, 6.14, 1.80518),
    (-78.521, 2.56, 1.6134),  # 10
    (89.435, 30.43, None),
    (-322.62, 5.42, 1.69895),
    (-57.304, 2.56, 1.7725),
    (1464.781, 11.38, None),
    (54.725, 6.65, 1.618),  # 15
    (1743.956, 0.1, None),
    (67.106, 3.68, 1.48749),
    (179.042, 5.84, None),
    (-325.511, 2.05, 1.60342),
    (41.901, 38.64, None),  # 20
    (130.27, 5.63, 1.60729),
    (-159.288, 10.23, None),
    (0.0, 2.05, 1.51633),
    (0.0, 71.541532, None),  # 24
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
