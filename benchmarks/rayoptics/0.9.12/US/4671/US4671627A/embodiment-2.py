"""Copying lens, 8 elements, 40.1 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 378.2154  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (18.5, 5.9, 1.755),  # 1
    (75.0, 1.5, 1.69895),
    (34.86, 0.13, None),
    (11.5, 1.9, 1.755),
    (14.098, 0.9, 1.68893),  # 5
    (8.201, 4.98, None),
    (0.0, 4.98, None),
    (-10.2, 0.9, 1.6727),
    (-23.0, 1.95, 1.755),
    (-14.364, 0.13, None),  # 10
    (-86.0, 1.5, 1.64769),
    (-500.0, 4.5, 1.755),
    (-20.058, 25.808, None),
    (0.0, 0.7, 1.51633),
    (0.0, 1.12696, None),  # 15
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
