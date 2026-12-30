"""Zoom lens, 13 elements, 9.228 to 43.805 mm, f/1.26 to 1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d10, d13, d24
    1: (1.495, 21.057, 14.215, 9.022435),
    2: (14.229, 15.225, 7.313, 9.022537),
    3: (20.085, 2.495, 14.187, 9.022423),
}


def rows(d5, d10, d13, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (84.146, 2.0, 1.80518),  # 1
        (35.583, 7.87, 1.58913),
        (-103.996, 0.1, None),
        (27.917, 4.07, 1.58913),
        (95.165, d5, None),  # 5
        (363.049, 0.9, 1.6935),
        (12.195, 2.61, None),
        (-16.671, 0.9, 1.6935),
        (13.785, 2.79, 1.80518),
        (-7680.848, d10, None),  # 10
        (34.169, 0.9, 1.80518),
        (16.119, 4.82, 1.62374),
        (-52.155, d13, None),
        (0.0, 1.68, None),
        (16.283, 4.35, 1.6968),  # 15
        (214.442, 3.63, None),
        (-18.519, 3.14, 1.7552),
        (46.639, 2.67, None),
        (103.505, 3.63, 1.65844),
        (-18.965, 0.54, None),  # 20
        (18.834, 3.7, 1.883),
        (-47.131, 1.78, None),
        (-18.952, 0.8, 1.92286),
        (1068.979, d24, None),  # 24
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
out["f_IV"] = None  # this program cannot calculate it
print(json.dumps(out))
