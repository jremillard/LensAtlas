"""Zoom lens, 12 elements, 36 to 132 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d13, d21
    1: (1.38, 34.36, 5.97, 40.448479),
    2: (13.43, 26.13, 2.89, 45.504351),
    3: (26.99, 15.14, 0.53, 54.274622),
    4: (35.77, 10.77, 0.46, 55.158619),
    5: (47.01, 4.29, 1.19, 52.36596),
}


def rows(d5, d11, d13, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (117.78, 1.8, 1.84666),  # 1
        (68.597, 8.24, 1.618),
        (435.054, 0.1, None),
        (77.697, 6.13, 1.67),
        (344.587, d5, None),  # 5
        (850.409, 1.11, 1.741),
        (20.382, 6.23, None),
        (-106.775, 1.0, 1.64328),
        (49.71, 2.13, None),
        (35.2, 3.31, 1.84666),  # 10
        (127.275, d11, None),
        (98.5, 2.15, 1.7725),
        (-208.36, d13, None),
        (20.253, 6.6, 1.54072),
        (-46.218, 1.21, 1.80518),  # 15
        (61.36, 12.69, None),
        (55.409, 2.1, 1.84666),
        (25.647, 5.55, 1.66446),
        (-28.799, 3.39, None),
        (-16.827, 1.2, 1.883),  # 20
        (-43.089, d21, None),  # 21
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
