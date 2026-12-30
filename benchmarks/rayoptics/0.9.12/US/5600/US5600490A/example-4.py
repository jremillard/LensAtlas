"""Zoom projection lens, 13 elements, 160.07 to 320.14 mm, f/4.4 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d23, d26
    1: (5.92, 67.18, 2.0, 14.155649),
    2: (15.88, 39.39, 19.83, 14.164134),
    3: (23.92, 7.59, 43.6, 14.153634),
}


def rows(d5, d12, d23, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (88.67, 3.9, 1.69895),  # 1
        (48.462, 17.31, 1.62299),
        (-1877.813, 0.2, None),
        (129.718, 3.13, 1.51633),
        (161.612, d5, None),  # 5
        (-289.221, 2.6, 1.51742),
        (58.173, 9.23, None),
        (-126.849, 2.4, 1.70154),
        (44.53, 5.7, 1.84666),
        (92.461, 6.1, None),  # 10
        (139.267, 4.24, 1.84666),
        (933.78, d12, None),
        (0.0, 1.0, None),
        (122.458, 9.75, 1.72),
        (-92.767, 0.39, None),  # 15
        (-84.927, 2.9, 1.62004),
        (-164.008, 14.01, None),
        (-104.108, 3.2, 1.67267),
        (123.108, 1.63, None),
        (222.287, 8.03, 1.618),  # 20
        (-119.459, 0.2, None),
        (-527.693, 4.11, 1.6968),
        (-192.612, d23, None),
        (0.0, 201.5, None),
        (140.077, 13.5, 1.51633),  # 25
        (96193.094, d26, None),  # 26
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
