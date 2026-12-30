"""Projection lens, 7 elements, 1 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.05  # no value depends on it
DISTANCE = 8.128027  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.3957, 0.1939, 1.72),  # 1
    (2.4014, 0.1921, None),
    (-0.3159, 0.0303, 1.80518),
    (0.5107, 0.0846, None),
    (-1.0159, 0.0546, 1.60311),  # 5
    (-0.4331, 0.0037, None),
    (2.5196, 0.1745, 1.757),
    (-0.5692, 0.0037, None),
    (-0.6627, 0.1387, 1.697),
    (-0.4418, 0.1477, 1.72825),  # 10
    (-0.5971, 0.0856, None),
    (0.71, 0.1196, 1.7725),
    (0.7761, 0.43431, None),  # 13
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = abs(magnification(lens))
print(json.dumps(out))
