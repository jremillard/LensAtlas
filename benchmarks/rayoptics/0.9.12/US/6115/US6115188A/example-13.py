"""Telephoto lens, 14 elements, 490.5 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (233.3, 15.0, 1.496999),  # 1
    (-694.478, 36.06, None),
    (115.681, 14.0, 1.496999),
    (1695.578, 3.6, None),
    (-500.911, 5.0, 1.7865),  # 5
    (173.774, 17.9, None),
    (114.513, 15.5, 1.43387),
    (-399.628, 0.71, None),
    (66.962, 8.0, 1.51633),
    (53.781, 25.0, None),  # 10
    (360.12, 8.0, 1.846659),
    (-129.705, 3.0, 1.850259),
    (119.592, 71.09, None),
    (114.524, 10.0, 1.691002),
    (-60.959, 2.5, 1.846659),  # 15
    (-229.737, 4.0, None),
    (0.0, 4.6, None),
    (116.346, 2.0, 1.6779),
    (42.845, 5.18, None),
    (-67.8, 2.86, 1.846658),  # 20
    (-31.608, 2.0, 1.733997),
    (128.914, 6.67, None),
    (124.945, 4.5, 1.48749),
    (-147.029, 5.0, None),
    (98.259, 4.5, 1.518206),  # 25
    (-282.836, 20.0, None),
    (0.0, 50.0, None),
    (0.0, 2.0, 1.51633),
    (0.0, 63.916046, None),  # 29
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
