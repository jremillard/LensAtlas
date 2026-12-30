"""Endoscope objective that also works as a magnifier, example 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d6, d9, d17
    1: (8.9224, 0.0584, 1.1039, 0.7745),
    2: (1.7157, 0.4539, 0.0075, 1.4752),
}


def rows(d6, d9, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.2567, 1.883),  # 1
        (0.8036, 0.6125, None),
        (4.3724, 0.6383, 1.8052),
        (-5.4262, 0.5047, None),
        (2.1172, 0.3102, 1.7337),  # 5
        (-2.4221, d6, None),
        (0.0, 0.0, None),
        (-5.183, 0.2139, 1.7843),
        (1.4608, d9, None),
        (4.2995, 0.5669, 1.79),  # 10
        (-2.7028, 0.0687, None),
        (1.9142, 0.984, 1.6173),
        (-1.8804, 0.2139, 1.7985),
        (4.4384, 0.1362, None),
        (-29.9828, 0.1925, 1.883),  # 15
        (2.3651, 0.5776, 1.6237),
        (-24.7677, d17, None),
        (0.0, 0.2059, 1.5163),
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
