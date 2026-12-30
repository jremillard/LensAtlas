"""Relay lens that steadies the picture, 1.24 times, f/2, table 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 11.321  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-127.164, 5.0, 1.83481),  # 1
    (-17.929, 1.35, None),
    (17.608, 6.84, 1.6968),
    (-17.608, 4.0, 1.6398),
    (11.97, 6.0, None),  # 5
    (-8.19, 3.0, 1.68893),
    (260.0, 5.7, 1.618),
    (-14.12, 5.42, None),
    (-139.993, 3.63, 1.804),
    (-28.608, 0.5, None),  # 10
    (0.0, 10.0, None),
    (91.023, 4.5, 1.49176),
    (-108.95, 9.749, None),
    (14.282, 6.5, 1.618),
    (39.361, 3.0, 1.53172),  # 15
    (9.29, 6.556, None),
    (-12.024, 2.0, 1.69895),
    (23.167, 6.558, 1.618),
    (-17.042, 3.948, None),
    (33.216, 4.782, 1.83481),  # 20
    (-70.538, 0.0, None),
    (0.0, 3.5, 1.51633),
    (0.0, 20.55742, None),  # 23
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
