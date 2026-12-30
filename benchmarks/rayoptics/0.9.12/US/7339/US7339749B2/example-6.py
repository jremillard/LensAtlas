"""Zoom lens, 6 elements, 6.447 to 18.553 mm, f/2.99 to 5.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (13.53, 5.5, 1.67),
    2: (6.29, 10.43, 1.0),
    3: (1.5, 17.27, 1.17),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.14, -0.000153377, -4.69559e-06, -3.81572e-07, 1.21558e-08),
    4: (0.0, -0.000383875, -1.32313e-05, 1.05382e-07, -1.33184e-09),
    6: (-222.219, -0.00044647, -0.000156452, 4.01062e-06, 0.0),
    7: (2.239, -0.000275746, -6.35509e-05, 2.00725e-06, 0.0),
    12: (-1.266, 0.000146615, -1.81005e-06, -4.95228e-08, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (300.05, 0.9, 1.804),  # 1
        (6.45, 1.8, None),
        (15.428, 2.0, 1.82114),
        (90.475, d4, None),
        (0.0, 0.0, None),  # 5
        (31.5, 1.8, 1.48749),
        (-8.912, 0.2, None),
        (5.451, 2.51, 1.6779),
        (-8.486, 0.8, 1.5927),
        (3.36, d10, None),  # 10
        (221.891, 2.3, 1.52542),
        (-10.272, d12, None),
        (0.0, 0.96, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.5, 1.51633),  # 15
        (0.0, 0.76, None),  # 16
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
