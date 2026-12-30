"""Relay lens that steadies the picture, 1.27 times, f/2, table 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 11.183  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-262.604, 5.0, 1.83481),  # 1
    (-18.282, 1.376, None),
    (20.743, 7.66, 1.6968),
    (-14.308, 3.987, 1.6398),
    (13.256, 5.449, None),  # 5
    (-8.174, 2.784, 1.68893),
    (335.476, 7.468, 1.618),
    (-15.05, 2.818, None),
    (-189.757, 3.779, 1.804),
    (-29.93, 0.5, None),  # 10
    (0.0, 10.0, None),
    (100.0, 2.6, 1.48749),
    (-100.0, 6.843, None),
    (14.208, 7.0, 1.618),
    (18.989, 3.0, 1.53172),  # 15
    (9.251, 5.872, None),
    (-12.15, 6.0, 1.69895),
    (26.622, 5.888, 1.618),
    (-18.921, 1.678, None),
    (35.122, 4.339, 1.83481),  # 20
    (-80.998, 0.0, None),
    (0.0, 3.5, 1.51633),
    (0.0, 25.08165, None),  # 23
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["image"] = focus(lens)
print(json.dumps(out))
