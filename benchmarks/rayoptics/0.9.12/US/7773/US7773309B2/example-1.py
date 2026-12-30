"""Zoom projection lens, 12 elements, focal length 1 to 1.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d11, d13, d20, d24
    1: (0.59068, 0.65322, 0.19276, 0.00578, -0.01187852),
    2: (0.36137, 0.53799, 0.33274, 0.21033, -0.0172271),
    3: (0.26026, 0.46787, 0.41882, 0.29548, -0.02077051),
}


def rows(d6, d11, d13, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (1.6655, 0.21342, 1.80642),  # 1
        (9.447, 0.04601, None),
        (3.1949, 0.06172, 1.51872),
        (0.7337, 0.31992, None),
        (-1.9943, 0.04448, 1.59143),  # 5
        (1.614, d6, None),
        (-2.4975, 0.04214, 1.81264),
        (1.0664, 0.25524, 1.72794),
        (-1.4846, 0.00376, None),
        (1.109, 0.13524, 1.81078),  # 10
        (8.9716, d11, None),
        (1.6931, 0.06791, 1.48915),
        (-8.9956, d13, None),
        (2.8153, 0.02743, 1.48915),
        (0.8122, 0.18567, None),  # 15
        (-0.4864, 0.03705, 1.76167),
        (1.7586, 0.22132, 1.48915),
        (-0.7059, 0.02796, None),
        (6.9657, 0.21871, 1.62287),
        (-1.0135, d20, None),  # 20
        (1.8403, 0.14846, 1.80634),
        (-10.7211, 0.34936, None),
        (0.0, 0.91801, 1.51825),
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
