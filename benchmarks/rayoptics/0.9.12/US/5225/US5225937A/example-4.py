"""Zoom lens, 14 elements, 1 to 7.5 mm, f/2.07 to 2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.12, 2.09, 0.18, 0.68387),
    2: (1.2, 0.66, 0.52, 0.699929),
    3: (1.92, 0.35, 0.12, 0.684135),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (7.458, 0.1582, 1.80518),  # 1
        (2.982, 0.6893, 1.51633),
        (-7.265, 0.0226, None),
        (2.464, 0.3955, 1.6968),
        (8.512, d5, None),  # 5
        (8.147, 0.0791, 1.7725),
        (0.986, 0.3181, None),
        (-1.208, 0.0791, 1.6968),
        (1.208, 0.3051, 1.84666),
        (22.233, d10, None),  # 10
        (-2.262, 0.0904, 1.6968),
        (-17.044, d12, None),
        (7.056, 0.3503, 1.65844),
        (-2.043, 0.1695, None),
        (0.0, 0.226, None),  # 15
        (3.044, 0.3164, 1.62374),
        (-5.888, 0.1099, None),
        (-2.097, 0.1017, 1.84666),
        (-35.931, 0.0169, None),
        (2.53, 0.2938, 1.63854),  # 20
        (-7.62, 1.5569, None),
        (120.444, 0.0791, 1.834),
        (1.335, 0.0814, None),
        (3.688, 0.2147, 1.51633),
        (-2.804, 0.0169, None),  # 25
        (1.31, 0.3051, 1.53172),
        (-405.406, 0.565, None),
        (0.0, 0.678, 1.51633),
        (0.0, d29, None),  # 29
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
