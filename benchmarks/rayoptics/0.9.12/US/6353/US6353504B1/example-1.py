"""Endoscope objective that also works as a magnifier, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d5, d7, d10
    1: (10.4159, 0.8375, 0.224, 0.7827),
    2: (1.391, 0.1382, 1.4271, 0.2789),
}


def rows(d5, d7, d10):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.2352, 1.883),  # 1
        (0.709, 0.7392, None),
        (0.0, 0.2352, 1.801),
        (1.3406, 0.793, 1.4875),
        (-1.3406, d5, None),  # 5
        (1.9743, 0.672, 1.4875),
        (-1.9743, d7, None),
        (0.0, 0.0, None),
        (0.0, 0.2016, 1.755),
        (1.2775, d10, None),  # 10
        (1.5301, 0.5846, 1.62),
        (0.0, 0.0672, None),
        (3.196, 0.7258, 1.4875),
        (-0.9583, 0.2352, 1.7859),
        (0.0, 0.0672, None),  # 15
        (1.557, 0.7795, 1.4875),
        (-1.557, 0.2352, 1.8467),
        (-7.0392, 0.603, None),
        (0.0, 2.0832, 1.5163),
        (0.0, 0.0, None),  # 20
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
