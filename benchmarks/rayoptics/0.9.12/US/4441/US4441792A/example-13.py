"""Projection lens, 7 elements, 1 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.05  # no value depends on it
DISTANCE = 8.134188  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.4235, 0.1596, 1.72),  # 1
    (-2.934, 0.156, None),
    (-0.4137, 0.0658, 1.80518),
    (0.5172, 0.1378, None),
    (-0.5814, 0.1784, 1.60311),  # 5
    (-0.5646, 0.0037, None),
    (1.7452, 0.1295, 1.757),
    (-1.0784, 0.0037, None),
    (2.934, 0.1099, 1.697),
    (-1.6199, 0.141, 1.72825),  # 10
    (7.2159, 0.1119, None),
    (0.6834, 0.1345, 1.7725),
    (1.0343, 0.349315, None),  # 13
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
