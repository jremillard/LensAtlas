"""Endoscope objective, 9 elements, 1.1 to 1.4 mm, f/7.55 to 7.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.055  # no value depends on it

POSITIONS = {  # d7, d11, d20
    1: (0.2, 1.9, -0.104901),
    2: (1.8, 0.3, -0.696352),
}


def rows(d7, d11, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.35, 1.883),  # 1
        (1.108, 1.17, None),
        (-2.1, 1.64, 1.72916),
        (-2.34, 0.05, None),
        (5.895, 1.03, 1.7725),  # 5
        (-2.751, 0.34, 1.95906),
        (-4.576, d7, None),
        (0.0, 0.03, None),
        (-17.951, 0.3, 1.7725),
        (1.424, 0.5, 1.5927),  # 10
        (22.538, d11, None),
        (4.648, 1.4, 1.48749),
        (-3.193, 0.05, None),
        (5.299, 1.7, 1.48749),
        (-2.13, 0.24, 1.95906),  # 15
        (-5.59, 1.38, None),
        (0.0, 0.75, 1.51633),
        (0.0, 0.01, 1.513),
        (0.0, 0.65, 1.5051),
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
