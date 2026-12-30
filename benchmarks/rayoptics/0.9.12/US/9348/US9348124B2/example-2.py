"""Telephoto projection zoom 165.2 to 231.1 mm, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 20000.0  # of the object

POSITIONS = {  # d4, d13, d15, d20, d24, d28
    1: (3.47, 48.3, 1.0, 33.24, 16.37, 39.04),
    2: (3.47, 2.04, 14.09, 31.75, 51.04, 39.04),
}


def rows(d4, d13, d15, d20, d24, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (291.53, 8.71, 1.8467),  # 1
        (-765.26, 18.14, None),
        (82.92, 10.21, 1.744),
        (325.21, d4, None),
        (242.28, 7.98, 1.4875),  # 5
        (-216.81, 5.0, 1.62),
        (86.63, 6.28, None),
        (260.28, 3.2, 1.6727),
        (59.02, 12.09, None),
        (-122.53, 2.4, 1.7283),  # 10
        (176.14, 0.65, None),
        (112.7, 4.28, 1.8467),
        (320.19, d13, None),
        (191.02, 8.86, 1.7725),
        (-171.24, d15, None),  # 15
        (129.52, 9.75, 1.4875),
        (-157.42, 2.2, 1.6889),
        (58.92, 2.83, None),
        (60.73, 9.59, 1.7725),
        (348.69, d20, None),  # 20
        (-89.7, 2.4, 1.5481),
        (103.85, 24.96, None),
        (507.26, 8.65, 1.497),
        (-83.23, d24, None),
        (103.47, 5.48, 1.8467),  # 25
        (401.61, 5.0, None),
        (0.0, 50.0, 1.5168),
        (0.0, d28, None),  # 28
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_2"] = focus(lens)
print(json.dumps(out))
