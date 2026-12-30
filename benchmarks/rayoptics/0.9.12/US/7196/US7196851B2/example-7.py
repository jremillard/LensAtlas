"""Zoom lens, 24 elements, 28.8 to 291.99 mm, f/3.45 to 5.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d22, d27, d35, d41, d43
    1: (1.8, 39.69, 2.34, 16.95, 1.99, 8.18, 38.999891),
    2: (28.59, 9.69, 13.21, 6.08, 7.4, 34.52, 38.978516),
    3: (62.92, 1.0, 16.29, 3.0, 2.03, 43.72, 38.925013),
}


def rows(d5, d14, d22, d27, d35, d41, d43):
    """Surfaces 1 to 43: radius (0 is flat), thickness, index."""
    return [
        (98.551, 3.0, 1.834),  # 1
        (59.47, 8.7, 1.496999),
        (1004.462, 0.15, None),
        (68.082, 6.31, 1.496999),
        (830.984, d5, None),  # 5
        (282.673, 1.9, 1.772499),
        (21.675, 6.52, None),
        (-153.161, 1.6, 1.834807),
        (53.032, 0.15, None),
        (35.15, 3.49, 1.698947),  # 10
        (134.601, 3.08, None),
        (-37.255, 1.4, 1.834807),
        (119.074, 3.4, 1.84666),
        (-62.45, d14, None),
        (0.0, 1.4, None),  # 15
        (133.785, 1.5, 1.805181),
        (54.93, 4.41, 1.48749),
        (-58.595, 0.15, None),
        (77.676, 2.84, 1.48749),
        (-177.325, 0.15, None),  # 20
        (44.747, 2.94, 1.572501),
        (304.019, d22, None),
        (-123.489, 1.5, 1.651597),
        (183.723, 1.46, None),
        (-78.748, 1.5, 1.622992),  # 25
        (30.113, 3.6, 1.805181),
        (113.618, d27, None),
        (446.193, 1.5, 1.84666),
        (35.578, 6.64, 1.48749),
        (-39.083, 0.15, None),  # 30
        (171.593, 3.26, 1.517417),
        (-89.047, 0.15, None),
        (36.619, 6.41, 1.496999),
        (-61.736, 1.5, 1.806098),
        (-142.697, d35, None),  # 35
        (234.444, 1.5, 1.834807),
        (23.318, 0.48, None),
        (24.136, 9.74, 1.620041),
        (-29.954, 0.15, None),
        (-31.189, 1.8, 1.712995),  # 40
        (42.831, d41, None),
        (-60.465, 4.0, 1.48749),
        (-39.054, d43, None),  # 43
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
