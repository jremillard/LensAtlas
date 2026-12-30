"""Ultra-high resolution reducing lens, 1/100, f/1.0, 10 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it
DISTANCE = 96.646  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (7.249, 0.27, 1.72151),  # 1
    (-26.95, 0.014, None),
    (1.796, 0.191, 1.51633),
    (1.222, 0.681, None),
    (3.288, 0.219, 1.51633),  # 5
    (1.205, 3.935, None),
    (-8.568, 0.459, 1.63854),
    (-2.256, 0.239, None),
    (5.154, 0.846, 1.51633),
    (-1.687, 0.14, 1.80518),  # 10
    (66.631, 0.136, None),
    (2.022, 0.414, 1.72342),
    (-63.263, 0.016, None),
    (1.622, 0.158, 1.80518),
    (0.783, 0.652, 1.6668),  # 15
    (3.491, 0.016, None),
    (1.326, 0.42, 1.7495),
    (0.833, 0.533359, None),  # 18
]


def build(table, distance=1e10, front=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
out["f_a"] = focal_length(build(ROWS[0:6]))
out["f_b"] = focal_length(build(ROWS[6:18]))
print(json.dumps(out))
