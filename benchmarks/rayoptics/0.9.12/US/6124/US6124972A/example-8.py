"""Zoom lens, 15 elements, 76.72 to 291.89 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d16, d21, d27
    1: (3.5, 37.0, 40.6, 9.7, 39.558752),
    2: (28.15, 21.31, 40.85, 8.4, 56.300016),
    3: (58.5, 2.0, 52.2, 2.0, 70.599937),
}


def rows(d5, d10, d16, d21, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (101.63, 2.8, 1.80518),  # 1
        (65.89, 6.8, 1.51633),
        (1548.89, 0.2, None),
        (207.11, 4.2, 1.48749),
        (-337.94, d5, None),  # 5
        (-125.77, 1.5, 1.7725),
        (151.03, 2.8, None),
        (-67.5, 1.5, 1.618),
        (44.49, 3.4, 1.84666),
        (125.21, d10, None),  # 10
        (0.0, 1.5, None),
        (157.7, 3.7, 1.48749),
        (-86.24, 0.2, None),
        (46.44, 5.7, 1.60311),
        (-78.17, 1.5, 1.834),  # 15
        (308.7, d16, None),
        (159.74, 4.6, 1.60311),
        (-35.11, 1.5, 1.80518),
        (-118.95, 0.2, None),
        (38.8, 4.0, 1.51633),  # 20
        (2284.84, d21, None),
        (-68.32, 1.5, 1.7725),
        (34.06, 3.6, None),
        (-162.72, 1.5, 1.6968),
        (98.0, 0.2, None),  # 25
        (49.2, 4.3, 1.80518),
        (-185.92, d27, None),  # 27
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
