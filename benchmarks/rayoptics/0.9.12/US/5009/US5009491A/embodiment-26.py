"""Zoom lens, 12 elements, 9.75 to 28 mm, f/0.97 to 1.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.49  # no value depends on it

POSITIONS = {  # d5, d11, d22
    1: (29.689, 1.9, 1.007062),
    2: (15.035, 9.938, 1.007091),
    3: (2.4, 29.842, 1.006921),
}


def rows(d5, d11, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (254.907, 1.2, 1.7725),  # 1
        (72.204, 1.5, None),
        (-90.326, 1.2, 1.7725),
        (20.147, 2.9, 1.84666),
        (50.677, d5, None),  # 5
        (93.503, 1.2, 1.84666),
        (36.155, 3.9, 1.7725),
        (-54.437, 0.1, None),
        (38.127, 1.2, 1.80518),
        (20.299, 3.9, 1.7725),  # 10
        (0.0, d11, None),
        (0.0, 1.5, None),
        (11.004, 5.0, 1.7725),
        (11.625, 2.9, None),
        (-26.791, 1.6, 1.7552),  # 15
        (10.947, 2.1, None),
        (-431.256, 2.2, 1.7725),
        (-15.839, 0.1, None),
        (15.076, 3.35, 1.7725),
        (-34.177, 2.72, None),  # 20
        (0.0, 4.9, 1.53996),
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
