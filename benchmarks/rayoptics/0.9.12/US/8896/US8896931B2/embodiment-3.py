"""Zoom lens, 8 elements, 6.7 to 32.16 mm, f/3.578 to 4.245. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.34  # no value depends on it

POSITIONS = {  # d6, d10, d13, d17
    1: (0.868, 16.62, 5.45, 8.398),
    2: (9.651, 7.84, 3.153, 10.695),
    3: (16.706, 0.78, 1.482, 12.365),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.686e-05, 2.632e-07, -2.265e-09, 0.0),
    2: (0.0, -1.707e-05, 1.526e-07, -2.138e-09, 0.0),
    3: (0.0, -1.802e-05, -6.94e-07, -2.95e-10, 0.0),
    4: (0.0, 1.803e-05, -7.876e-07, 1.311e-09, 0.0),
    5: (0.0, 4.343e-05, -3.532e-07, 2.255e-10, 0.0),
    6: (0.0, 3.446e-05, -3.186e-07, 0.0, 0.0),
    7: (0.0, 0.0005158, -1.702e-06, 0.0, 0.0),
    8: (0.0, -0.0006024, 3.534e-05, -1.285e-06, 2.57e-08),
    9: (0.0, -1.694e-05, 3.739e-05, -8.957e-07, 0.0),
    10: (0.0, 9.751e-05, 3.181e-05, -1.243e-06, 0.0),
    11: (0.0, 0.0003371, 2.528e-05, 7.64e-07, -9.118e-08),
    12: (0.0, 0.0006439, 4.387e-05, 0.0, 0.0),
    14: (0.0, -0.0007671, -2.306e-05, -1.518e-06, 1.05e-07),
    15: (0.0, -0.001218, 2.279e-05, 0.0, 0.0),
    16: (0.0, -0.0013, 2.176e-05, 1.327e-06, 0.0),
}  # fmt: skip


def rows(d6, d10, d13, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (217.539, 0.8, 1.6349),  # 1
        (30.579, 0.1, None),
        (22.783, 1.4, 1.5311),
        (46.348, 0.15, None),
        (34.882, 3.979, 1.5311),  # 5
        (-27.706, d6, None),
        (-12.149, 0.7, 1.5311),
        (5.451, 2.581, None),
        (9.066, 1.558, 1.6349),
        (15.168, d10, None),  # 10
        (6.933, 0.934, 1.5311),
        (10.064, 1.0, None),
        (0.0, d13, None),
        (7.193, 3.3, 1.4971),
        (-11.908, 0.902, None),  # 15
        (11.799, 0.55, 1.6349),
        (5.623, d17, None),
        (0.0, 0.38, 1.5523),
        (0.0, 1.84, None),
        (0.0, 0.5, 1.5168),  # 20
        (0.0, 0.99, None),  # 21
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
