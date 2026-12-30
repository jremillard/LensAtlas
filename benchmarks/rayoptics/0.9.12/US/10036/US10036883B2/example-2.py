"""Endoscope zoom objective, 8 elements, 0.99 to 1.28 mm, f/7 to 8.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.049  # no value depends on it

POSITIONS = {  # object distance, d5, d11
    1: (14.9, 0.83, 0.261),
    2: (2.56, 0.28, 0.811),
}


def rows(d5, d11):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.348, 1.883),  # 1
        (1.119, 0.657, None),
        (0.0, 0.348, 1.72916),
        (0.804, 0.278, 1.84666),
        (9.45, d5, None),  # 5
        (0.0, 0.075, None),
        (1.433, 0.435, 1.883),
        (4.916, 0.212, None),
        (0.0, 0.261, 1.92286),
        (0.854, 0.565, 1.816),  # 10
        (-1.519, d11, None),
        (-0.871, 0.261, 1.816),
        (-1.875, 0.044, None),
        (0.0, 0.443, 1.84666),
        (-2.22, 0.97, None),  # 15
        (0.0, 0.87, 1.51407),
        (0.0, 0.227, 1.51),
        (0.0, 0.027, None),  # 18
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
