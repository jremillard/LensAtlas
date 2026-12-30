"""Telephoto lens, 9 elements, 105 mm, f/2.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d8, d13
    1: (1e10, 50.807, 26.1738, 3.2798),
    2: (214.52, 27.7489, 18.4878, 34.024),
    3: (139.55, 3.1652, 14.2634, 62.832),
}


def rows(d2, d8, d13):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (0.0, 10.0, 1.5168),  # 1
        (0.0, d2, None),
        (89.823, 5.0, 1.6935),
        (-707.62, 0.7, None),
        (34.111, 6.0, 1.6935),  # 5
        (88.402, 1.9, None),
        (213.408, 1.8, 1.69895),
        (29.951, d8, None),
        (-31.034, 1.8, 1.61293),
        (-1000.0, 7.0, 1.79668),  # 10
        (-40.625, 0.5, None),
        (146.003, 4.5, 1.6935),
        (-148.202, d13, None),
        (240.705, 4.0, 1.69895),
        (-71.725, 6.3, None),  # 15
        (-52.83, 2.0, 1.80454),
        (44.789, 6.8, None),
        (46.213, 5.0, 1.57501),
        (395.564, 40.648533, None),  # 19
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
