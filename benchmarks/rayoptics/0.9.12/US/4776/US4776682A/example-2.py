"""Projection lens for a cathode ray tube, 100 mm F/1.4, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d8
    1: (1844.745, 7.5, 12.96),
    2: (2357.665, 6.98, 12.73),
    3: (4237.87, 6.57, 10.94),
}


def rows(d4, d8):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (190.69, 6.08, 1.66152),  # 1
        (-491.75, 0.33, None),
        (64.97, 11.5, 1.60548),
        (244.23, d4, None),
        (-432.99, 3.49, 1.69417),  # 5
        (66.21, 37.15, None),
        (88.81, 23.8, 1.60548),
        (-175.8, d8, None),
        (122.6, 14.28, 1.51825),
        (528.7, 29.82, None),  # 10
        (-51.01, 4.24, 1.73429),
        (0.0, 0.72, None),
        (0.0, 10.0, 1.54212),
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
