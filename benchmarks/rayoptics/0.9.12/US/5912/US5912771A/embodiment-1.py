"""Zoom lens, 10 elements, 4.63 to 13.2 mm, f/2.1 to 2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d10, d20, d22
    1: (1.5, 11.89, 1.89, -0.001656254),
    2: (6.1, 5.69, 3.49, 0.001598527),
    3: (7.94, 1.17, 6.17, 0.00342627),
}


def rows(d4, d10, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (19.614, 1.0, 1.80518),  # 1
        (13.652, 0.8, None),
        (15.401, 2.64, 1.6968),
        (128.99, d4, None),
        (12.905, 1.0, 1.7725),  # 5
        (4.329, 2.14, None),
        (-16.464, 0.9, 1.7725),
        (22.618, 0.19, None),
        (9.504, 1.47, 1.84666),
        (32.729, d10, None),  # 10
        (0.0, 0.85, None),
        (28.017, 1.56, 1.804),
        (-21.797, 0.1, None),
        (7.476, 2.32, 1.6779),
        (-20.492, 1.0, 1.84666),  # 15
        (15.606, 1.14, None),
        (7.94, 2.0, 1.80518),
        (4.059, 0.81, None),
        (6.678, 3.0, 1.7725),
        (1804.5, d20, None),  # 20
        (0.0, 3.3, 1.51823),
        (0.0, d22, None),  # 22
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
