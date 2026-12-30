"""Camera lens, 11 elements, 8.01 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.4  # no value depends on it

POSITIONS = {  # object distance, d4, d24
    1: (1e10, 1.77, 11.612),
    2: (262.29, 1.53, 11.852),
    3: (107.24, 1.207, 12.175),
}


def rows(d4, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (18.925, 1.21, 2.001),  # 1
        (10.146, 3.61, None),
        (-619.215, 1.9, 2.00069),
        (-37.213, d4, None),
        (62.585, 0.86, 2.001),  # 5
        (9.148, 1.9, None),
        (1776.272, 2.54, 1.92119),
        (-16.285, 0.38, None),
        (-12.725, 6.62, 1.7725),
        (-33.582, 0.1, None),  # 10
        (43.883, 3.43, 1.6516),
        (-14.039, 2.21, None),
        (0.0, 3.82, None),
        (0.0, 1.7, None),
        (0.0, 2.12, None),  # 15
        (-7.411, 0.7, 1.54072),
        (14.53, 2.88, 1.59282),
        (-9.692, 0.91, None),
        (64.205, 0.77, 2.00069),
        (16.206, 0.63, None),  # 20
        (62.998, 2.42, 1.59282),
        (-18.027, 0.1, None),
        (16.032, 2.79, 1.59282),
        (-62.808, d24, None),
        (0.0, 0.75, 1.51633),  # 25
        (0.0, 1.02643, None),  # 26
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
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
