"""Zoom lens, 11 elements, 70 to 200.1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d18
    1: (0.5, 60.85, 65.86035),
    2: (13.15, 30.67, 66.22231),
    3: (17.57, 0.5, 66.86605),
}


def rows(d5, d10, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (62.78, 3.5, 1.837),  # 1
        (39.2, 8.0, 1.585),
        (1101.93, 0.35, None),
        (59.82, 5.0, 1.469),
        (-965.01, d5, None),  # 5
        (-1904.32, 4.5, 1.849),
        (-55.47, 1.8, 1.697),
        (41.13, 4.0, None),
        (-52.09, 2.0, 1.67),
        (121.67, d10, None),  # 10
        (43.19, 8.5, 1.492),
        (-27.18, 1.5, 1.849),
        (-79.28, 16.06, None),
        (112.81, 5.0, 1.839),
        (-63.6, 17.0, None),  # 15
        (-29.31, 2.0, 1.744),
        (47.23, 4.0, 1.491),
        (-45.85, d18, None),  # 18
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
