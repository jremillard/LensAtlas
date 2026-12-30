"""Zoom lens, 15 elements, 1 to 7.6 mm, f/1.6 to 2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.12, 2.43, 0.28, 0.9826415),
    2: (1.59, 0.56, 0.68, 0.9738811),
    3: (2.4, 0.34, 0.09, 0.9492869),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (10.41, 0.16, 1.80518),  # 1
        (3.65, 0.6, 1.60311),
        (-9.35, 0.01, None),
        (3.02, 0.34, 1.6968),
        (8.56, d5, None),  # 5
        (15.4, 0.08, 1.7725),
        (1.24, 0.33, None),
        (-1.51, 0.08, 1.6968),
        (1.51, 0.22, 1.84666),
        (-115.3, d10, None),  # 10
        (-2.56, 0.09, 1.6968),
        (-22.89, d12, None),
        (12.62, 0.41, 1.60311),
        (-2.02, 0.08, None),
        (0.0, 0.17, None),  # 15
        (2.98, 0.36, 1.60311),
        (-7.46, 0.17, None),
        (-2.15, 0.12, 1.80518),
        (-29.28, 0.01, None),
        (2.54, 0.42, 1.58267),  # 20
        (-5.48, 1.45, None),
        (-58.4, 0.08, 1.834),
        (1.44, 0.12, None),
        (6.35, 0.21, 1.49831),
        (-2.54, 0.01, None),  # 25
        (1.52, 0.32, 1.56384),
        (-7.76, 0.42, None),
        (0.0, 0.34, 1.51633),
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
