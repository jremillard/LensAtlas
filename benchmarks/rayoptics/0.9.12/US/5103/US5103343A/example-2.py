"""Zoom lens, 10 elements, 8.24 to 23.28 mm, f/2.5 to 2.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.41  # no value depends on it

POSITIONS = {  # d5, d11, d12, d20, d22
    1: (0.97, 11.38, 2.98, 1.8, 4.022057),
    2: (7.02, 5.33, 2.52, 2.27, 4.018858),
    3: (10.84, 1.51, 4.24, 0.54, 4.023274),
}


def rows(d5, d11, d12, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (69.504, 1.2, 1.80518),  # 1
        (21.499, 4.2, 1.51633),
        (-74.05, 0.15, None),
        (17.198, 3.0, 1.7725),
        (61.259, d5, None),  # 5
        (-1418.696, 0.8, 1.7725),
        (6.448, 2.41, None),
        (-133.744, 0.8, 1.7725),
        (15.064, 0.15, None),
        (10.396, 1.8, 1.84666),  # 10
        (43.858, d11, None),
        (0.0, d12, None),
        (111.454, 2.0, 1.834),
        (-17.483, 0.15, None),
        (6.762, 2.4, 1.60311),  # 15
        (685.757, 0.5, None),
        (-31.604, 2.5, 1.84666),
        (6.23, 0.87, None),
        (15.541, 2.0, 1.7725),
        (-19.653, d20, None),  # 20
        (0.0, 6.0, 1.51633),
        (0.0, d22, None),  # 22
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
