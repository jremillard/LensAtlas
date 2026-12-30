"""Projection zoom lens, 17 elements, 1 to 1.86 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.05  # no value depends on it

POSITIONS = {  # d10, d16, d18, d21, d30, d34
    1: (1.006, 2.187, 0.17, 0.891, 0.192, -0.001064694),
    2: (0.478, 1.252, 1.385, 0.32, 1.008, -0.001152316),
    3: (0.374, 0.033, 1.81, 0.3, 1.927, -0.003265208),
}


def rows(d10, d16, d18, d21, d30, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (3.736, 0.132, 1.8052),  # 1
        (2.262, 0.388, None),
        (4.051, 0.425, 1.7725),
        (65.47, 0.009, None),
        (3.465, 0.098, 1.7725),  # 5
        (1.596, 0.4, None),
        (9.85, 0.085, 1.7725),
        (2.346, 0.335, None),
        (-5.925, 0.077, 1.7292),
        (6.361, d10, None),  # 10
        (-3.83, 0.082, 1.5163),
        (7.234, 0.293, 1.834),
        (-6.248, 0.009, None),
        (4.978, 0.086, 1.7283),
        (1.448, 0.691, 1.738),  # 15
        (-7.355, d16, None),
        (3.659, 0.218, 1.7292),
        (-25.269, d18, None),
        (0.0, 0.085, None),
        (-3.12, 0.051, 1.5174),  # 20
        (-32.006, d21, None),
        (19.71, 0.056, 1.699),
        (2.119, 0.04, None),
        (3.658, 0.281, 1.497),
        (-1.633, 0.068, None),  # 25
        (-1.13, 0.06, 1.804),
        (4.215, 0.38, 1.497),
        (-1.666, 0.009, None),
        (9.572, 0.46, 1.497),
        (-1.61, d30, None),  # 30
        (8.982, 0.226, 1.744),
        (-6.607, 0.313, None),
        (0.0, 3.409, 1.5163),
        (0.0, d34, None),  # 34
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
