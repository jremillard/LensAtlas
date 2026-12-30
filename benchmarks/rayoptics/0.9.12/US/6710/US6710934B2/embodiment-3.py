"""Zoom lens, 7 elements, 5.91 to 17.11 mm, f/2.84 to 4.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (16.3, 5.222, 2.691, 1.707176),
    2: (6.01, 11.777, 2.691, 1.704335),
    3: (2.452, 18.338, 2.691, 1.699521),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.697695, 1.04106e-05, 2.70822e-06, -1.37393e-07, 1.33649e-09),
    6: (-3.016323, -0.000227999, -2.57731e-05, 6.33424e-07, -7.03879e-08),
    12: (-35.579202, -0.000725275, 2.99853e-05, -7.06392e-07, 4.67696e-09),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (250.0, 1.3, 1.751),  # 1
        (5.063, 1.66, None),
        (8.74, 2.09, 1.785),
        (27.755, d4, None),
        (0.0, 0.64, None),  # 5
        (8.283, 2.7, 1.515),
        (-14.699, 0.1, None),
        (11.28, 1.95, 1.804),
        (-5.377, 0.6, 1.648),
        (4.457, d10, None),  # 10
        (37.5, 1.74, 1.515),
        (-16.768, d12, None),
        (0.0, 2.35, 1.517),
        (0.0, d14, None),  # 14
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
