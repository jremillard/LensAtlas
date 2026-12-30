"""Converter lens, 11 elements, 82.56 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.6  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11, d21
    1: (1e10, 1.0, 44.015),
    2: (982.308, 5.682, 39.333),
}


def rows(d11, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (41.0, 4.6, 1.79631),  # 1
        (197.9, 0.1, None),
        (21.4, 4.7, 1.78797),
        (32.6, 1.0, None),
        (51.0, 1.1, 1.74),  # 5
        (16.2, 13.1, None),
        (-16.5, 1.3, 1.74),
        (-100.0, 5.4, 1.74443),
        (-20.64, 0.1, None),
        (204.3, 3.45, 1.79631),  # 10
        (-49.652, d11, None),
        (133.224, 2.5, 1.59507),
        (-51.185, 0.5, None),
        (-190.941, 1.0, 1.84042),
        (24.05, 0.5, None),  # 15
        (27.742, 4.0, 1.59507),
        (-109.987, 1.5, None),
        (-31.5, 1.0, 1.84042),
        (2854.3, 0.1, None),
        (37.807, 2.5, 1.53172),  # 20
        (111.841, d21, None),  # 21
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
out["bf_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
