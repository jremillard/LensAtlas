"""Zoom lens, 13 elements, 1 to 5.7 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d27
    1: (0.17, 2.59, 0.27, 0.807346),
    2: (1.76, 0.7, 0.56, 0.809112),
    3: (2.31, 0.56, 0.15, 0.809526),
}


def rows(d5, d10, d12, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (7.98, 0.173, 1.80518),  # 1
        (3.677, 0.791, 1.51633),
        (-10.945, 0.02, None),
        (3.01, 0.458, 1.60311),
        (11.966, d5, None),  # 5
        (7.156, 0.125, 1.7725),
        (1.37, 0.333, None),
        (-1.793, 0.111, 1.6968),
        (1.793, 0.305, 1.84666),
        (13.585, d10, None),  # 10
        (-1.469, 0.125, 1.6968),
        (-2.934, d12, None),
        (3.874, 0.305, 1.702),
        (-5.142, 0.208, None),
        (0.0, 0.278, None),  # 15
        (5.499, 0.319, 1.744),
        (-10.325, 0.138, None),
        (-1.821, 0.138, 1.80518),
        (-23.096, 0.097, None),
        (3.628, 0.388, 1.7725),  # 20
        (-3.061, 0.833, None),
        (2.701, 0.319, 1.71299),
        (-3.168, 0.069, None),
        (-1.707, 0.111, 1.80518),
        (-8.327, 0.555, None),  # 25
        (0.0, 0.833, 1.51633),
        (0.0, d27, None),  # 27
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
