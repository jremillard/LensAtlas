"""Zoom projection lens, 1.1 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d12, d14
    1: (0.441, 0.335, 0.29, 0.302),
    2: (0.394, 0.309, 0.38, 0.286),
    3: (0.351, 0.285, 0.472, 0.261),
}


def rows(d4, d8, d12, d14):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (1.416, 0.051, 1.804),  # 1
        (0.795, 0.313, None),
        (-3.798, 0.051, 1.51633),
        (1.782, d4, None),
        (3.647, 0.249, 1.713),  # 5
        (-2.315, 0.008, None),
        (1.513, 0.161, 1.78472),
        (6.706, d8, None),
        (-11.765, 0.038, 1.84666),
        (1.611, 0.003, None),  # 10
        (1.745, 0.154, 1.63854),
        (-1.641, d12, None),
        (1.404, 0.038, 1.62299),
        (0.826, d14, None),
        (-0.534, 0.042, 1.80518),  # 15
        (4.242, 0.309, 1.51633),
        (-0.76, 0.008, None),
        (-32.755, 0.265, 1.7725),
        (-1.258, 0.008, None),
        (2.815, 0.218, 1.834),  # 20
        (-6.295, 0.3, None),
        (0.0, 1.167, 1.51633),
        (0.0, 0.08063645, None),  # 23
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
