"""Reproduction lens, 8 elements, 81.08 to 79.93 mm, f/5 to 4.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d13
    1: (414.6649, 8.13, 54.113369),
    2: (488.1614, 4.708, 54.061233),
    3: (594.9742, 1.276, 54.098047),
}


def rows(d10, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (102.957, 4.5, 1.7432),  # 1
        (540.0, 3.64, None),
        (23.86, 5.69, 1.741),
        (50.0, 4.44, 1.71736),
        (20.325, 24.4, None),  # 5
        (-14.548, 2.0, 1.6668),
        (-43.733, 5.26, 1.7725),
        (-20.16, 0.1, None),
        (0.0, 3.79, 1.60717),
        (-65.76, d10, None),  # 10
        (-287.519, 2.48, 1.80518),
        (109.125, 5.94, 1.6727),
        (-109.125, d13, None),  # 13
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


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
