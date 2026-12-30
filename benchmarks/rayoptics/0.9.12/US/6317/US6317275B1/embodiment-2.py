"""Camera lens, 9 elements, 148.5 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d11
    1: (1e10, 9.19, 22.28),
    2: (6028.2, 11.91, 19.56),
    3: (1187.7, 24.6, 6.87),
}


def rows(d8, d11):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (134.156, 5.91, 1.60311),  # 1
        (-12805.839, 0.2, None),
        (47.838, 7.33, 1.618),
        (105.735, 0.2, None),
        (39.971, 7.01, 1.618),  # 5
        (96.984, 0.28, None),
        (107.696, 3.45, 1.64769),
        (27.846, d8, None),
        (505.01, 3.19, 1.80518),
        (-241.61, 3.0, 1.65844),  # 10
        (60.895, d11, None),
        (-67.959, 3.0, 1.57501),
        (43.747, 8.25, 1.56883),
        (-68.712, 10.41, None),
        (93.937, 4.42, 1.70154),  # 15
        (929.932, 74.085323, None),  # 16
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
