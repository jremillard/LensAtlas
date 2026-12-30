"""Zoom lens, 8 elements, 5.06 to 24.27 mm, f/3.37 to 4.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d8, d14, d16
    1: (0.67, 12.76, 2.81, 2.67),
    2: (4.57, 4.53, 8.3, 3.09),
    3: (15.91, 1.15, 8.66, 2.96),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.41315e-05, 4.18374e-08, -9.02777e-10, 4.86502e-12),
    5: (0.005, 0.000404887, -6.53532e-06, 6.53892e-08, -1.64331e-10),
    6: (-0.124, -0.000171542, 1.45171e-05, -1.1757e-06, 1.72357e-08),
    10: (-0.078, -0.000330111, 4.86037e-05, 3.10752e-06, 9.9837e-07),
    11: (0.0, 0.00189564, 0.000106499, 6.77189e-06, 2.318e-06),
    15: (0.0, -7.77744e-05, 1.98878e-05, -7.24814e-07, 9.65808e-09),
}  # fmt: skip


def rows(d4, d8, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (99.053, 0.8, 2.0017),  # 1
        (36.64, 0.1, None),
        (23.602, 2.72, 1.76802),
        (-61.57, d4, None),
        (-18.955, 0.84, 1.816),  # 5
        (6.082, 2.15, None),
        (15.037, 1.72, 2.10227),
        (42.0, d8, None),
        (0.0, 0.1, None),
        (4.594, 2.61, 1.58913),  # 10
        (-14.782, 0.1, None),
        (7.013, 1.29, 1.6779),
        (35.08, 0.8, 2.00069),
        (3.735, d14, None),
        (14.317, 2.07, 1.7433),  # 15
        (-56.567, d16, None),
        (0.0, 0.4, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 20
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
