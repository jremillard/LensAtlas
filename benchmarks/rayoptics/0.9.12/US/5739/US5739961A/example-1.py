"""Zoom lens, 11 elements, 1 to 12.5 mm, f/1.85 to 2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d17, d24
    1: (0.17, 4.44, 2.11, 1.026122),
    2: (2.92, 1.39, 1.31, 2.139513),
    3: (4.75, 0.26, 1.8, 0.9590353),
}


def rows(d6, d12, d17, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (15.449, 0.26, 1.84666),  # 1
        (6.09, 0.28, None),
        (9.215, 0.83, 1.6968),
        (-64.894, 0.04, None),
        (4.815, 0.96, 1.6968),  # 5
        (51.436, d6, None),
        (15.137, 0.17, 1.7725),
        (1.407, 0.63, None),
        (-4.105, 0.15, 1.72),
        (1.987, 0.17, None),  # 10
        (2.307, 0.48, 1.84666),
        (14.465, d12, None),
        (0.0, 0.33, None),
        (6.786, 0.65, 1.58313),
        (-3.034, 0.11, None),  # 15
        (-2.251, 0.22, 1.60342),
        (-3.452, d17, None),
        (3.16, 0.17, 1.84666),
        (1.761, 0.74, 1.51633),
        (-6.35, 0.04, None),  # 20
        (51.743, 0.41, 1.48749),
        (-6.787, 1.09, None),
        (0.0, 1.09, 1.51633),
        (0.0, d24, None),  # 24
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
