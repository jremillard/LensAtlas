"""Telephoto projection zoom 149.2 to 209.1 mm, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 18000.0  # of the object

POSITIONS = {  # d4, d7, d11, d13, d20, d24, d28
    1: (2.41, 13.78, 40.29, 1.0, 5.92, 0.8, 26.02),
    2: (2.41, 11.8, 1.0, 22.83, 7.42, 18.74, 26.02),
}


def rows(d4, d7, d11, d13, d20, d24, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (188.35, 10.16, 1.8467),  # 1
        (-3630.92, 15.8, None),
        (77.5, 10.32, 1.4875),
        (221.73, d4, None),
        (146.94, 9.46, 1.4875),  # 5
        (-322.32, 3.2, 1.5481),
        (68.65, d7, None),
        (-395.12, 2.4, 1.6727),
        (89.88, 20.93, None),
        (-124.23, 2.8, 1.7847),  # 10
        (-349.58, d11, None),
        (143.55, 9.45, 1.741),
        (-178.3, d13, None),
        (169.34, 5.8, 1.713),
        (-1060.92, 0.2, None),  # 15
        (100.06, 10.57, 1.4875),
        (-113.68, 2.4, 1.6727),
        (42.6, 4.98, None),
        (43.58, 14.57, 1.7725),
        (146.55, d20, None),  # 20
        (-221.51, 2.3, 1.6034),
        (51.1, 45.27, None),
        (-81.96, 5.27, 1.5317),
        (-57.0, d24, None),
        (88.17, 7.14, 1.8467),  # 25
        (7446.86, 5.0, None),
        (0.0, 40.0, 1.5168),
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
