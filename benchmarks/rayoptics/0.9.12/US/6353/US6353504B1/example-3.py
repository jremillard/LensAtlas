"""Endoscope objective that also works as a magnifier, example 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d5, d7, d8, d10
    1: (10.4774, 0.7137, 0.2009, 0.1233, 0.5576),
    2: (1.4871, 0.0663, 0.8483, 0.4532, 0.2276),
}


def rows(d5, d7, d8, d10):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.2704, 1.883),  # 1
        (0.7039, 0.4557, None),
        (0.0, 0.2366, 1.7847),
        (1.4303, 0.6827, 1.6204),
        (-1.7002, d5, None),  # 5
        (2.1876, 0.5408, 1.5891),
        (-1.6275, d7, None),
        (0.0, d8, None),
        (-9.6848, 0.2366, 1.755),
        (1.0736, d10, None),  # 10
        (1.4196, 0.676, 1.5163),
        (-12.5825, 0.2102, None),
        (1.5114, 1.1356, 1.4875),
        (-0.9768, 0.2366, 1.8467),
        (-3.2433, 1.3135, None),  # 15
        (0.0, 0.2028, 1.5163),
        (0.0, 0.0, None),  # 17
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
