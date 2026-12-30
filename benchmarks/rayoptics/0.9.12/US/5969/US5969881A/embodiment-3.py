"""Zoom lens, 8 elements, 28.6 to 55 mm, f/4.1 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (23.803, 35.997961),
    2: (10.264, 43.926911),
    3: (1.0, 54.359909),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (41.891, 1.1, 1.66998),  # 1
        (17.973, 5.945, None),
        (-189.501, 1.1, 1.744),
        (32.039, 1.973, None),
        (27.926, 2.936, 1.71736),  # 5
        (328.874, d6, None),
        (0.0, 0.1, None),
        (31.338, 1.805, 1.6968),
        (-312.039, 0.101, None),
        (14.569, 3.438, 1.60311),  # 10
        (40.719, 0.371, None),
        (375.14, 6.0, 1.807),
        (12.883, 1.112, None),
        (40.741, 5.627, 1.60311),
        (-12.4, 1.04, 1.6398),  # 15
        (-31.443, d16, None),  # 16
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
