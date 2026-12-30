"""Zoom lens, 8 elements, 10 to 25 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.5  # no value depends on it

POSITIONS = {  # d2, d6, d8, d24
    1: (0.6, 3.0, 13.992, 0.203264),
    2: (8.626, 3.099, 5.867, 0.205002),
    3: (15.492, 0.8, 1.3, 0.20352),
}


def rows(d2, d6, d8, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (29.8807, 3.2, 1.6968),  # 1
        (0.0, d2, None),
        (79.3576, 0.9, 1.6968),
        (12.9097, 2.0, None),
        (-30.3117, 0.9, 1.6968),  # 5
        (36.1067, d6, None),
        (33.0804, 1.6, 1.84666),
        (0.0, d8, None),
        (0.0, 1.5, None),
        (13.3289, 5.0, 1.7725),  # 10
        (-17.6804, 0.25, None),
        (-11.9299, 1.0, 1.78472),
        (11.9299, 4.4506, None),
        (96.9053, 3.2, 1.7725),
        (-14.0181, 0.15, None),  # 15
        (49.3141, 2.2, 1.7725),
        (-61.4813, 4.6, None),
        (0.0, 9.4, 1.51633),
        (0.0, 5.1, 1.54771),
        (0.0, 0.9, None),  # 20
        (0.0, 0.7, 1.51633),
        (0.0, 0.31, None),
        (0.0, 0.6, 1.48749),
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
