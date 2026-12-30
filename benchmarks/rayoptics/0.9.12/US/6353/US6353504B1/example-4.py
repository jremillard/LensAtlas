"""Endoscope objective that also works as a magnifier, example 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d5, d7, d8, d10
    1: (10.5167, 0.7308, 0.2029, 0.125, 0.5463),
    2: (1.4248, 0.097, 0.8366, 0.4419, 0.2295),
}


def rows(d5, d7, d8, d10):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.2375, 1.883),  # 1
        (0.7207, 0.7438, None),
        (0.0, 0.2375, 1.7847),
        (1.657, 0.5903, 1.5225),
        (-1.5012, d5, None),  # 5
        (1.9372, 0.5021, 1.5725),
        (-1.9588, d7, None),
        (0.0, d8, None),
        (-4.0632, 0.2375, 1.755),
        (1.1789, d10, None),  # 10
        (1.9154, 0.5632, 1.62),
        (-9.1872, 0.0679, None),
        (2.0103, 0.7192, 1.4875),
        (-1.5811, 0.2375, 1.834),
        (-11.5561, 0.0679, None),  # 15
        (2.1307, 0.7531, 1.54),
        (-1.3981, 0.2375, 1.8467),
        (-8.7698, 0.4339, None),
        (0.0, 2.1033, 1.5163),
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
