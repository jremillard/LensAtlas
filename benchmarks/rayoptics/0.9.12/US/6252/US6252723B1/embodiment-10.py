"""Endoscope objective with zoom, 6 elements, 1.14 to 1.53 mm, f/7.3 to 12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.057  # no value depends on it

POSITIONS = {  # d9, d11, d20
    1: (0.15, 1.32311, 0.0596),
    2: (1.32311, 0.15, 0.0947),
}


def rows(d9, d11, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.26, 1.883),  # 1
        (0.7216, 0.4587, None),
        (0.0, 0.4, 1.52287),
        (0.0, 0.03, None),
        (0.0, 0.62, 1.514),  # 5
        (0.0, 0.04, None),
        (3.6037, 0.6175, 1.883),
        (-1.8142, 0.05, None),
        (0.0, d9, None),
        (-8.7484, 0.2, 1.90135),  # 10
        (2.585, d11, None),
        (0.0, 0.0, None),
        (3.6204, 0.6208, 1.883),
        (-3.7375, 0.05, None),
        (4.4029, 0.8061, 1.51633),  # 15
        (-1.6972, 0.2, 1.84666),
        (39.0105, 1.2038, None),
        (0.0, 1.1, 1.51633),
        (0.0, 0.8, 1.51633),
        (0.0, d20, None),  # 20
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
