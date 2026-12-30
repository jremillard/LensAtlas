"""Relay lens that steadies the picture, 1.26 times, f/2, table 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 9.309  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (108.765, 5.0, 1.83481),  # 1
    (-30.0, 2.873, None),
    (15.842, 4.194, 1.7725),
    (-60.915, 1.1, 1.6398),
    (11.218, 6.398, None),  # 5
    (-8.402, 2.441, 1.71736),
    (-844.136, 6.418, 1.618),
    (-13.682, 1.0, None),
    (-272.821, 4.345, 1.804),
    (-27.855, 1.0, None),  # 10
    (0.0, 0.0, None),
    (30.808, 7.85, 1.7725),
    (209.807, 15.658, None),
    (-28.609, 4.3, 1.84666),
    (25.243, 8.252, None),  # 15
    (129.244, 7.2, 1.618),
    (-23.629, 0.761, None),
    (26.758, 7.4, 1.713),
    (202.322, 0.0, None),
    (0.0, 3.5, 1.51633),  # 20
    (0.0, 20.58015, None),  # 21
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
