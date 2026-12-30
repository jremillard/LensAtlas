"""Reproduction lens, 12 elements, 491.4 to 492.2 mm, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d10, d15, d20
    1: (654.0, 17.21, 10.48, 14.09, 1379.4),
    2: (829.3, 11.92, 19.25, 10.61, 1200.3),
    3: (1012.6, 10.0, 21.87, 9.91, 1014.8),
    4: (1195.8, 10.73, 19.27, 11.78, 831.6),
    5: (1371.1, 14.25, 10.65, 16.88, 656.8),
}


def rows(d5, d10, d15, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (190.495, 6.0, 1.78472),  # 1
        (113.337, 20.0, 1.62041),
        (-1254.7, 1.0, None),
        (154.416, 10.0, 1.62041),
        (506.725, d5, None),  # 5
        (1013.4, 3.94, 1.717),
        (127.044, 11.8, None),
        (-304.601, 3.94, 1.51633),
        (146.785, 9.85, 1.68893),
        (2845.8, d10, None),  # 10
        (-2845.8, 9.85, 1.68893),
        (-146.785, 3.94, 1.51633),
        (304.601, 11.8, None),
        (-127.044, 3.94, 1.717),
        (-1013.4, d15, None),  # 15
        (-506.725, 10.0, 1.62041),
        (-154.416, 1.0, None),
        (1254.7, 20.0, 1.62041),
        (-113.337, 6.0, 1.78472),
        (-190.495, d20, None),  # 20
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
lens = build(table, distance=distance)
out["m_1"] = abs(magnification(lens))
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = abs(magnification(lens))
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_3"] = abs(magnification(lens))
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table)
out["f_4"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_4"] = abs(magnification(lens))
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table)
out["f_5"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_5"] = abs(magnification(lens))
print(json.dumps(out))
