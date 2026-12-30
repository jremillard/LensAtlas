"""Zoom lens, 13 elements, 100 to 282 mm, f/4 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d20, d25
    1: (142.62, 4.08, 125.8028),
    2: (38.58, 26.27, 168.8939),
    3: (2.69, 46.83, 208.8026),
}


def rows(d10, d20, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (450.19, 15.6, 1.60311),  # 1
        (0.0, 0.41, None),
        (254.91, 6.6, 1.804),
        (74.26, 30.85, None),
        (1204.96, 15.6, 1.63636),  # 5
        (-212.06, 2.68, None),
        (-191.28, 4.81, 1.804),
        (309.12, 3.85, None),
        (119.84, 10.34, 1.80518),
        (214.93, d10, None),  # 10
        (152.88, 10.17, 1.713),
        (-3599.03, 0.45, None),
        (88.56, 10.24, 1.7725),
        (173.85, 10.82, None),
        (88.57, 9.17, 1.6968),  # 15
        (187.04, 3.4, None),
        (1411.42, 7.73, 1.84666),
        (58.88, 7.49, None),
        (223.89, 19.65, 1.7495),
        (-171.18, d20, None),  # 20
        (-886.8, 6.01, 1.56732),
        (-263.09, 3.68, 1.79952),
        (197.27, 9.28, None),
        (258.37, 7.87, 1.64769),
        (-533.85, d25, None),  # 25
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
