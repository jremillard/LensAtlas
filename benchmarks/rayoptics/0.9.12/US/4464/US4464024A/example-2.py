"""Reproduction lens, 6 elements, 1 mm, f/3.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.05  # no value depends on it
DISTANCE = 23.8345  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.48399, 0.0783, 1.66755),  # 1
    (-2.63178, 0.0456, None),
    (-0.70558, 0.0361, 1.69895),
    (0.53163, 0.111, None),
    (-1.14783, 0.1254, 1.7725),  # 5
    (-0.52277, 0.0053, None),
    (1.18547, 0.1502, 1.7725),
    (-0.59792, 0.0494, 1.62004),
    (-11.56119, 0.138, None),
    (2.64809, 0.0494, 1.57501),  # 10
    (0.7028, 0.552508, None),
    (0.0, 0.1162, 1.51633),
    (0.0, 0.0, None),  # 13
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
out["magnification"] = magnification(lens)
print(json.dumps(out))
