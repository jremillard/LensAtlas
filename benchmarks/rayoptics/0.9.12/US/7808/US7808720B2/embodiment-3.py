"""Zoom lens, 6 elements, 6.36 to 18.6 mm, f/2.8 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d10, d12, d16
    1: (11.84, 3.93, 2.92, 0.304316),
    2: (5.71, 9.11, 1.94, 0.309658),
    3: (1.1, 16.1, 1.5, 0.297025),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.00010045, -2.4056e-05, 1.4601e-06, -4.4492e-08),
    4: (0.0, -0.00044351, -1.6507e-05, 9.1367e-07, -3.5404e-08),
    6: (-1.0, 0.00013059, 7.0136e-06, 1.6071e-06, 0.0),
    7: (0.0, 0.00052414, 1.0338e-05, 1.0924e-06, 0.0),
    11: (0.0, 8.8153e-05, 8.6423e-06, 8.3515e-07, 5.599e-09),
    12: (0.0, 0.00032272, -8.708e-06, 1.6425e-06, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (148.181, 0.7, 1.7725),  # 1
        (6.763, 1.4, None),
        (11.321, 1.6, 1.60641),
        (49.534, d4, None),
        (0.0, 0.6, None),  # 5
        (5.264, 1.4, 1.76802),
        (-27.91, 0.1, None),
        (16.818, 1.5, 1.8061),
        (-6.061, 0.9, 1.71736),
        (3.304, d10, None),  # 10
        (19.838, 1.9, 1.54358),
        (-13.242, d12, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 15
        (0.0, d16, None),  # 16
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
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
