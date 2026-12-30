"""Telephoto lens, 12 elements, 300 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (102.94, 19.43, 1.43387),  # 1
    (-478.84, 1.23, None),
    (95.65, 19.13, 1.497),
    (-261.16, 0.07, None),
    (-259.44, 5.63, 1.7859),  # 5
    (315.96, 0.51, None),
    (57.52, 6.14, 1.60342),
    (46.9, 40.32, None),
    (-265.67, 6.14, 1.80518),
    (-74.81, 2.56, 1.6134),  # 10
    (85.57, 29.12, None),
    (615.62, 5.83, 1.5927),
    (-57.12, 1.84, 1.804),
    (199.96, 6.73, None),
    (197.19, 4.3, 1.497),  # 15
    (-125.85, 2.79, None),
    (-45.39, 1.53, 1.6398),
    (-1058.69, 13.53, None),
    (-163.69, 5.11, 1.6935),
    (-51.78, 0.1, None),  # 20
    (205.04, 4.09, 1.618),
    (-313.2, 120.150229, None),  # 22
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
