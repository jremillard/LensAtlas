"""Interchangeable zoom part and relay for a television camera, 11 to 110 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21  # not given in the patent
EPD = 0.58  # no value depends on it

POSITIONS = {  # d8, d13, d16
    1: (0.29, 61.77, 3.98),
    2: (60.06, 2.0, 3.98),
}


def rows(d8, d13, d16):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (131.9, 4.0, 1.69895),  # 1
        (76.2, 1.85, None),
        (77.2, 18.0, 1.43387),
        (-352.4, 0.2, None),
        (85.1, 12.9, 1.43387),  # 5
        (-3676.0, 0.2, None),
        (65.4, 4.5, 1.6968),
        (70.7, d8, None),
        (0.0, 1.5, 1.713),
        (27.2, 8.55, None),  # 10
        (-39.8, 1.5, 1.713),
        (27.5, 5.5, 1.80518),
        (307.9, d13, None),
        (-34.7, 1.25, 1.8061),
        (25.8, 4.65, 1.80518),  # 15
        (-689.9, d16, None),
        (-306.5, 1.5, 1.69895),
        (40.5, 8.0, 1.51633),
        (-48.7, 0.2, None),
        (75.7, 4.5, 1.67003),  # 20
        (-85.8, 55.0, None),
        (210.5, 1.8, 1.8061),
        (41.1, 1.0, None),
        (43.8, 8.25, 1.60311),
        (-156.9, 0.2, None),  # 25
        (65.9, 4.25, 1.48749),
        (202.1, 0.65, None),
        (51.4, 1.5, 1.80518),
        (29.4, 8.0, 1.6228),
        (-185.2, 44.81568, None),  # 30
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
print(json.dumps(out))
