"""Telephoto lens, 9 elements, 105 mm, f/2.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d8, d13
    1: (1e10, 45.3697, 21.0513, 3.3988),
    2: (209.51, 27.3999, 15.0614, 27.3586),
    3: (132.03, 3.1559, 16.3609, 50.3031),
}


def rows(d2, d8, d13):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (0.0, 10.0, 1.5168),  # 1
        (0.0, d2, None),
        (79.083, 5.2, 1.6935),
        (-469.898, 0.5, None),
        (34.439, 5.8, 1.717),  # 5
        (89.16, 1.5, None),
        (238.015, 1.8, 1.69895),
        (28.653, d8, None),
        (-28.174, 1.8, 1.62588),
        (-5000.0, 7.0, 1.78797),  # 10
        (-37.123, 0.5, None),
        (144.075, 4.5, 1.6935),
        (-111.214, d13, None),
        (-539.646, 3.5, 1.74077),
        (-64.266, 5.8, None),  # 15
        (-51.846, 2.0, 1.79668),
        (43.104, 9.8, None),
        (49.665, 6.0, 1.53172),
        (-247.379, 42.582413, None),  # 19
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
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
