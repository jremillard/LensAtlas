"""Zoom lens, 13 elements, 1 to 5.86 mm, f/1.4 to 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d25, d27
    1: (0.1, 0.18, 1.58, 0.73, 0.2173448),
    2: (1.49, 0.29, 0.71, 1.49, 0.2171636),
    3: (2.41, 0.29, 0.19, 2.01, 0.2262085),
}


def rows(d5, d10, d12, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (8.948, 0.23, 1.84666),  # 1
        (4.072, 0.86, 1.60311),
        (-12.429, 0.01, None),
        (3.762, 0.45, 1.60311),
        (12.372, d5, None),  # 5
        (3.626, 0.1, 1.883),
        (1.154, 0.6, None),
        (-1.09, 0.1, 1.6968),
        (1.712, 0.45, 1.84666),
        (-2.917, d10, None),  # 10
        (-1.701, 0.1, 1.6968),
        (-6.44, d12, None),
        (0.0, 0.12, None),
        (12.966, 0.45, 1.6968),
        (-2.619, 0.02, None),  # 15
        (2.325, 0.45, 1.6968),
        (-62.217, 0.26, None),
        (-2.478, 0.12, 1.84666),
        (-41.365, 0.02, None),
        (2.445, 0.5, 1.60311),  # 20
        (-5.038, 0.3, None),
        (1.692, 0.12, 1.80518),
        (0.97, 0.33, None),
        (2.096, 0.32, 1.6968),
        (12.152, d25, None),  # 25
        (0.0, 0.55, 1.51633),
        (0.0, d27, None),  # 27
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
