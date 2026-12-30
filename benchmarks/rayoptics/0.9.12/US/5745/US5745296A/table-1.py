"""Lens of a direct imagesetter, 25 times smaller, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 450.0  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d28
    1: (17.25, 360.48, 18.0039),
    2: (100.0, 360.48, 17.87494),
    3: (27.25, 350.48, 18.00155),
    4: (7.25, 370.48, 18.00576),
}


def rows(d2, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (0.0, 47.0, 1.52485),  # 1
        (-370.0, d2, None),
        (198.8, 18.0, 1.4948),
        (-533.0, 69.4, None),
        (-73.562, 5.0, 1.63114),  # 5
        (81.685, 19.92, None),
        (135.029, 9.8, 1.4948),
        (-65.656, 35.3, None),
        (93.72, 2.0, 1.50347),
        (20.79, 6.5, None),  # 10
        (31.514, 3.5, 1.71354),
        (-2824.027, 0.35, None),
        (10.0, 5.3, 1.50347),
        (35.19, 0.7, None),
        (20.874, 1.2, 1.66888),  # 15
        (7.4, 5.15, None),
        (0.0, 4.09, None),
        (-5.748, 1.2, 1.66888),
        (-25.828, 4.0, 1.50347),
        (-9.2, 0.25, None),  # 20
        (-24.12, 4.0, 1.50347),
        (-12.8, 0.2, None),
        (59.8, 3.5, 1.50347),
        (-49.4, 0.1, None),
        (40.04, 3.5, 1.50347),  # 25
        (-131.719, 0.1, None),
        (50.0, 3.0, 1.50347),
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_4"] = magnification(lens)
print(json.dumps(out))
