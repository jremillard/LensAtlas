"""Zoom lens, 12 elements, 9.75 to 28 mm, f/0.97 to 1.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.49  # no value depends on it

POSITIONS = {  # d5, d11, d22
    1: (29.673, 1.9, 0.9933401),
    2: (15.028, 9.943, 0.9933161),
    3: (2.4, 29.858, 0.9937454),
}


def rows(d5, d11, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (151.072, 1.2, 1.7725),  # 1
        (64.402, 1.5, None),
        (-80.021, 1.2, 1.7725),
        (20.318, 2.9, 1.84666),
        (51.533, d5, None),  # 5
        (118.331, 3.8, 1.7725),
        (-26.118, 1.2, 1.84666),
        (-48.623, 0.1, None),
        (38.174, 1.2, 1.80518),
        (20.011, 3.9, 1.7725),  # 10
        (0.0, d11, None),
        (0.0, 1.5, None),
        (11.13, 5.0, 1.7725),
        (11.851, 2.9, None),
        (-27.066, 1.6, 1.7552),  # 15
        (11.288, 2.1, None),
        (-1596.042, 2.2, 1.7725),
        (-15.84, 0.1, None),
        (15.351, 3.35, 1.7725),
        (-38.647, 2.72, None),  # 20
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
