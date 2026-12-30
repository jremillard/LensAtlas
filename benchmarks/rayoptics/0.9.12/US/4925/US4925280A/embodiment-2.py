"""Zoom lens, 8 elements, 8 to 48 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.4  # no value depends on it

POSITIONS = {  # d5, d9, d10, d16
    1: (2.919, 31.225, 3.38, 20.61019),
    2: (20.311, 13.833, 1.028, 22.96204),
    3: (33.684, 0.461, 2.486, 21.50396),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -0.000255, 8.9987e-07, -3.8912e-08),
    13: (0.0, 5.005e-06, 1.0923e-06, 1.1184e-08),
    16: (0.0, 0.00020324, 1.0271e-06, 3.1161e-09),
}  # fmt: skip


def rows(d5, d9, d10, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (110.1796, 2.0, 1.80518),  # 1
        (38.6937, 8.4799, 1.60738),
        (-324.538, 0.1348, None),
        (33.6224, 4.4969, 1.70154),
        (83.9146, d5, None),  # 5
        (-29.7705, 0.9993, 1.60311),
        (9.2021, 10.7439, None),
        (-36.9407, 1.5214, 1.84666),
        (-27.3789, d9, None),
        (0.0, d10, None),  # 10
        (23.8062, 2.4523, 1.7495),
        (-237.6984, 8.6644, None),
        (-12.2633, 0.7081, 1.84666),
        (-153.3824, 0.5697, None),
        (20.6467, 3.7184, 1.6031),  # 15
        (-10.832, d16, None),  # 16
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
