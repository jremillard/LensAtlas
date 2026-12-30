"""Zoom lens, 14 elements, 1 to 5.6 mm, f/1.2 to 1.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.1382, 2.0793, 0.3093, 0.587751),
    2: (2.07853, 0.3254, 0.1228, 0.586916),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (7.47, 0.129, 1.80518),  # 1
        (3.339, 0.688, 1.51633),
        (-11.535, 0.016, None),
        (2.809, 0.494, 1.60311),
        (14.059, d5, None),  # 5
        (6.826, 0.086, 1.6968),
        (1.24, 0.371, None),
        (-1.576, 0.086, 1.6968),
        (1.62, 0.322, 1.84666),
        (16.384, d10, None),  # 10
        (-3.168, 0.086, 1.6968),
        (55.988, d12, None),
        (32.126, 0.483, 1.713),
        (-2.137, 0.107, None),
        (0.0, 0.215, None),  # 15
        (3.8, 0.387, 1.65844),
        (-7.744, 0.178, None),
        (-2.469, 0.107, 1.80518),
        (-11.113, 0.016, None),
        (2.817, 0.301, 1.58913),  # 20
        (43.421, 1.398, None),
        (4.926, 0.086, 1.80518),
        (1.793, 0.132, None),
        (5.745, 0.333, 1.51633),
        (-2.317, 0.016, None),  # 25
        (2.1, 0.311, 1.51633),
        (-12.874, 0.43, None),
        (0.0, 0.591, 1.51633),
        (0.0, d29, None),  # 29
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
