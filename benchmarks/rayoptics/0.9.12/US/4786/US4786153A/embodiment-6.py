"""Macro lens, 7 elements, 51.5 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d11, d15
    1: (1e10, 4.302, 0.6, 38.5004),
    2: (132.879, 4.823, 2.417, 60.3883),
    3: (79.9281, 4.802, 6.206, 77.09694),
}


def rows(d6, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (40.5017, 3.6069, 1.72916),  # 1
        (1165.0549, 0.135, None),
        (18.9963, 3.1449, 1.7725),
        (29.6782, 1.4, None),
        (90.0652, 1.7, 1.65016),  # 5
        (12.8155, d6, None),
        (0.0, 4.0, None),
        (-11.5012, 1.85, 1.80518),
        (-14.3165, 0.15, None),
        (62.8013, 4.0, 1.72916),  # 10
        (-24.7292, d11, None),
        (-118.5352, 1.4, 1.58144),
        (31.9202, 1.6, None),
        (-392.9991, 3.144, 1.58913),
        (-37.28, d15, None),  # 15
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
