"""Zoom projection lens, 1.15 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d12, d14
    1: (0.257, 0.285, 0.206, 0.312),
    2: (0.198, 0.247, 0.335, 0.28),
    3: (0.151, 0.215, 0.457, 0.235),
}


def rows(d4, d8, d12, d14):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (1.452, 0.046, 1.65844),  # 1
        (0.654, 0.253, None),
        (-1.656, 0.046, 1.51633),
        (4.095, d4, None),
        (6.635, 0.142, 1.7725),  # 5
        (-2.169, 0.008, None),
        (1.208, 0.166, 1.8061),
        (-152.27, d8, None),
        (-7.254, 0.035, 1.80518),
        (1.919, 0.003, None),  # 10
        (2.118, 0.134, 1.62041),
        (-1.508, d12, None),
        (1.493, 0.035, 1.48749),
        (0.776, d14, None),
        (-0.475, 0.038, 1.80518),  # 15
        (2.972, 0.281, 1.58913),
        (-0.72, 0.008, None),
        (-21.862, 0.194, 1.83481),
        (-1.405, 0.008, None),
        (2.424, 0.198, 1.834),  # 20
        (-4.617, 0.2, None),
        (0.0, 1.009, 1.51633),
        (0.0, 0.0450981, None),  # 23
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
