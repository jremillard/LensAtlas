"""Projection lens for a cathode ray tube, 100 mm F/1.4, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d8
    1: (1818.814, 7.44, 12.48),
    2: (2330.762, 6.61, 12.19),
    3: (4156.567, 6.03, 10.68),
}


def rows(d4, d8):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (76.04, 7.84, 1.66152),  # 1
        (278.87, 0.32, None),
        (89.44, 9.71, 1.60548),
        (1026.64, d4, None),
        (-202.69, 3.45, 1.69417),  # 5
        (51.35, 25.75, None),
        (92.65, 22.77, 1.60548),
        (-177.09, d8, None),
        (119.31, 23.64, 1.51825),
        (-112.02, 30.66, None),  # 10
        (-47.37, 4.19, 1.73429),
        (0.0, 6.62, None),
        (0.0, 12.7, 1.54212),
        (0.0, 0.0, None),  # 14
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
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
