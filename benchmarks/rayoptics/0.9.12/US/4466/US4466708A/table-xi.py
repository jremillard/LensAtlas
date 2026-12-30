"""Zoom lens, 10 elements, 82.6 to 193.6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d19
    1: (2.2, 53.4, 89.33428),
    2: (16.6, 28.4, 89.79362),
    3: (23.5, 0.7, 90.08317),
}


def rows(d5, d10, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (61.9, 3.0, 1.785),  # 1
        (39.4, 8.1, 1.517),
        (143.15, 0.1, None),
        (69.85, 6.0, 1.517),
        (-366.91, d5, None),  # 5
        (125.63, 2.0, 1.834),
        (65.49, 3.85, None),
        (-79.89, 2.0, 1.756),
        (22.26, 5.05, 1.805),
        (66.31, d10, None),  # 10
        (0.0, 0.5, None),
        (27.73, 5.0, 1.537),
        (-78.71, 0.15, None),
        (23.4, 3.9, 1.489),
        (67.23, 1.3, None),  # 15
        (-98.07, 2.4, 1.66),
        (20.17, 4.5, None),
        (222.67, 3.5, 1.796),
        (-134.85, d19, None),  # 19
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
