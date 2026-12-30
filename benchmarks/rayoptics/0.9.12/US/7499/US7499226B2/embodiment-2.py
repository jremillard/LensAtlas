"""Magnifying endoscope objective, 9 elements, 1.733 to 1.842 mm, f/7.16 to 7.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.087  # no value depends on it

POSITIONS = {  # object distance, d10, d14
    1: (18.0, 0.16, 2.25),
    2: (3.38, 0.79, 1.61),
    3: (1.8, 1.34, 1.07),
}


def rows(d10, d14):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.36, 1.883),  # 1
        (1.246, 0.73, None),
        (0.0, 0.62, 1.514),
        (0.0, 0.5, 1.52287),
        (0.0, 0.57, None),  # 5
        (31.448, 0.88, 1.48749),
        (-2.017, 0.05, None),
        (3.576, 1.2, 1.48749),
        (-1.879, 0.24, 1.84666),
        (-3.339, d10, None),  # 10
        (0.0, 0.02, None),
        (0.0, 0.28, 1.48749),
        (1.678, 0.52, 1.84666),
        (1.703, d14, None),
        (19.018, 1.29, 1.48749),  # 15
        (-2.749, 0.02, None),
        (2.793, 1.22, 1.60311),
        (-9.649, 0.42, 1.92286),
        (4.696, 0.87, None),
        (0.0, 1.6, 1.51633),  # 20
        (0.0, 0.0, None),  # 21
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
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
