"""Zoom lens, 14 elements, 1 to 7.6 mm, f/1.4 to 2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.11, 2.46, 0.28, 0.901982),
    2: (1.59, 0.59, 0.67, 0.90139),
    3: (2.39, 0.37, 0.08, 0.893596),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (10.54, 0.16, 1.80518),  # 1
        (3.75, 0.66, 1.60311),
        (-9.54, 0.01, None),
        (3.05, 0.39, 1.6968),
        (8.52, d5, None),  # 5
        (15.52, 0.08, 1.7725),
        (1.28, 0.34, None),
        (-1.55, 0.07, 1.6968),
        (1.55, 0.23, 1.84666),
        (61.61, d10, None),  # 10
        (-2.57, 0.1, 1.6968),
        (-23.46, d12, None),
        (11.39, 0.47, 1.63854),
        (-2.22, 0.08, None),
        (0.0, 0.17, None),  # 15
        (3.93, 0.49, 1.60311),
        (-3.93, 0.16, None),
        (-2.1, 0.13, 1.80518),
        (-35.02, 0.01, None),
        (2.33, 0.53, 1.58267),  # 20
        (-7.16, 1.42, None),
        (-36.12, 0.08, 1.834),
        (1.43, 0.14, None),
        (6.69, 0.24, 1.49831),
        (-2.46, 0.01, None),  # 25
        (1.52, 0.36, 1.56384),
        (-7.33, 0.42, None),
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
