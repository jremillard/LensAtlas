"""Zoom lens, 12 elements, 76.049 to 145.973 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d10, d13, d22
    1: (1e10, 2.521, 22.465, 8.451, 51.91861),
    2: (3755.1, 5.545, 22.465, 8.451, 51.91863),
    3: (1e10, 28.646, 0.763, 4.027, 51.92038),
    4: (7500.9, 30.139, 0.763, 4.027, 51.92037),
}


def rows(d5, d10, d13, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (108.94, 6.5, 1.62041),  # 1
        (-111.2308, 2.5, 1.80518),
        (-599.8178, 0.2, None),
        (127.8805, 4.0, 1.48749),
        (-1049.4154, d5, None),  # 5
        (-141.5722, 4.0, 1.84666),
        (-42.568, 1.7, 1.51633),
        (57.7618, 4.4, None),
        (-42.1712, 1.4, 1.6228),
        (128.1566, d10, None),  # 10
        (145.1361, 6.5, 1.60729),
        (-26.7115, 2.0, 1.7847),
        (-61.1277, d13, None),
        (0.0, 1.5, None),
        (23.9982, 6.7, 1.48749),  # 15
        (832.5575, 0.7, None),
        (568.476, 2.1369, 1.834),
        (80.9286, 19.371, None),
        (70.496, 3.2, 1.8044),
        (-624.5135, 5.18, None),  # 20
        (-20.0501, 2.0, 1.7725),
        (-36.8514, d22, None),  # 22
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_4"] = magnification(lens)
print(json.dumps(out))
