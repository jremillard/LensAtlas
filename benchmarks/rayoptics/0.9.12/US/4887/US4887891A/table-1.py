"""Zoom lens for a microfilm reader, 25.9 to 33.8 mm, F/2.8 to F/3.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d16
    1: (1335.8, 3.2, 15.4413),
    2: (1307.6, 5.857, 9.3283),
    3: (1324.9, 8.516, 4.6401),
}


def rows(d10, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (25.51, 3.5, 1.834),  # 1
        (-92.188, 0.0, None),
        (0.0, 2.0, None),
        (-14.978, 1.8, 1.721),
        (31.2, 2.5, None),  # 5
        (-104.566, 2.5, 1.713),
        (-16.265, 0.1, None),
        (49.696, 1.0, 1.67339),
        (13.787, 4.3, 1.6583),
        (-27.797, d10, None),  # 10
        (-24.367, 2.0, 1.80518),
        (-16.128, 3.0, None),
        (-14.036, 1.1, 1.717),
        (15.154, 0.335, None),
        (15.256, 2.6, 1.671),  # 15
        (318.607, d16, None),  # 16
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
out["m_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
print(json.dumps(out))
