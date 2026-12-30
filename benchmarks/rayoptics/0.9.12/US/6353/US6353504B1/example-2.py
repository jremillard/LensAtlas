"""Endoscope objective that also works as a magnifier, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d4, d7, d9
    1: (8.6983, 0.7689, 0.2576, 0.4109),
    2: (1.6727, 0.1137, 1.1375, 0.1862),
}


def rows(d4, d7, d9):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.2476, 1.883),  # 1
        (0.7273, 0.4714, None),
        (22.8131, 0.6022, 1.7292),
        (-2.2319, d4, None),
        (1.5723, 0.3346, 1.4875),  # 5
        (-1.2488, 0.0, None),
        (0.0, d7, None),
        (-3.8154, 0.2342, 1.801),
        (1.1588, d9, None),
        (1.8406, 0.5687, 1.713),  # 10
        (-4.4132, 0.0678, None),
        (1.3614, 1.0773, 1.5163),
        (-1.0451, 0.2342, 1.8467),
        (14.9304, 0.0243, None),
        (0.0, 0.2409, 1.713),  # 15
        (1.4891, 0.6022, 1.7847),
        (-18.7405, 0.5065, None),
        (0.0, 0.2007, 1.5163),
        (0.0, 0.0, None),  # 19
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
out["image_2"] = focus(lens)
print(json.dumps(out))
