"""Reproduction lens, 6 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it
DISTANCE = 8.942211  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (3.2586, 0.1701, 1.51633),  # 1
    (0.8763, 0.4454, None),
    (0.7429, 0.2531, 1.72),
    (-3.5722, 0.1458, None),
    (-0.4965, 0.0537, 1.74077),  # 5
    (1.7323, 0.0287, None),
    (-3.3017, 0.1539, 1.755),
    (-0.5374, 0.0328, None),
    (5.6263, 0.1144, 1.755),
    (-1.3686, 0.0775, None),  # 10
    (1.6475, 0.0871, 1.53172),
    (1.1006, 0.9315, None),
    (0.0, 0.0426, 1.51633),
    (0.0, -0.00013, None),  # 14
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
