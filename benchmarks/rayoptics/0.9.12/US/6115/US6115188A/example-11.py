"""Telephoto lens, 14 elements, 490.43 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (191.078, 16.0, 1.496999),  # 1
    (-837.511, 60.0, None),
    (148.397, 11.0, 1.496999),
    (-2763.679, 2.89, None),
    (-359.504, 5.0, 1.834807),  # 5
    (221.369, 0.3, None),
    (111.847, 13.5, 1.43387),
    (-521.704, 0.3, None),
    (60.0, 8.0, 1.51633),
    (50.66, 26.25, None),  # 10
    (21073.76, 4.5, 1.846659),
    (-289.113, 3.0, 1.804),
    (134.845, 94.24, None),
    (0.0, 3.0, None),
    (123.705, 2.0, 1.805177),  # 15
    (48.507, 7.5, 1.622992),
    (-225.974, 1.5, None),
    (96.072, 4.5, 1.846659),
    (-179.965, 2.0, 1.622992),
    (44.217, 5.19, None),  # 20
    (-109.53, 2.0, 1.806098),
    (103.109, 3.0, None),
    (195.226, 4.0, 1.622992),
    (-295.92, 0.2, None),
    (75.744, 4.0, 1.772499),  # 25
    (341.622, 30.0, None),
    (0.0, 20.0, None),
    (0.0, 2.0, 1.51633),
    (0.0, 77.287344, None),  # 29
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
