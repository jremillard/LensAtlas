"""Copier lens 482.6 mm, F/16, 1:1, with prisms that stretch the image in one direction. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it
DISTANCE = 900.4  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (96.0, 22.66, 1.589),  # 1
    (-301.0, 5.8, 1.548),
    (90.9, 7.39, None),
    (145.812, 4.5, 1.74),
    (58.25, 1.39, None),  # 5
    (61.303, 6.5, 1.755),
    (166.3, 7.94, None),
    (0.0, 6.6, 1.589),
    (0.0, 4.1, 1.62),
    (0.0, 6.2, None),  # 10
    (0.0, 5.44, 1.62),
    (0.0, 8.6, 1.589),
    (0.0, 6.38, None),
    (-166.3, 6.5, 1.755),
    (-61.303, 1.39, None),  # 15
    (-58.25, 4.5, 1.74),
    (-145.812, 7.39, None),
    (-90.9, 5.8, 1.548),
    (301.0, 22.66, 1.589),
    (-96.0, 892.6208, None),  # 20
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
out["track"] = None  # this program cannot calculate it
print(json.dumps(out))
