"""Relay lens that steadies the picture, 1.26 times, f/2, table 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 11.315  # of the object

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
    (117.0, 5.0, 1.48749),
    (-28.36, 1.5, 1.56883),
    (-65.867, 5.06, None),
    (14.12, 6.5, 1.618),  # 15
    (25.647, 3.0, 1.53172),
    (9.2, 8.04, None),
    (-11.05, 4.0, 1.69895),
    (43.733, 5.7, 1.618),
    (-17.179, 0.1, None),  # 20
    (46.58, 4.29, 1.83481),
    (-46.58, 0.0, None),
    (0.0, 3.5, 1.51633),
    (0.0, 24.35826, None),  # 24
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
