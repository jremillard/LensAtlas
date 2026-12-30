"""Zoom lens, 8 elements, 38.9 to 149.998 mm, f/4.79 to 13.38. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d9, d13, d17
    1: (0.22966, 1.26045, 1.66686, 13.14006, 7.144009),
    2: (0.20916, 10.60613, 1.64151, 7.59327, 26.936291),
    3: (0.14744, 17.2256, 1.54087, 3.58522, 69.60153),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.2485e-05, 4.8108e-07, 3.5843e-09, 1.4395e-10),
    4: (0.0, 7.3233e-05, 5.0761e-07, 1.6623e-08, 3.1165e-11),
    5: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    8: (0.0, -0.0001762, -2.0071e-05, 4.4917e-07, -3.9443e-08),
    9: (0.0, -0.00038193, -2.1704e-05, -5.3608e-08, -1.5986e-08),
    13: (0.0, 0.00036523, 5.7051e-06, 5.8546e-08, -2.55e-09),
    14: (0.0, 6.9325e-05, 4.5484e-06, -6.1047e-08, 4.3884e-10),
    15: (0.0, -0.00028736, 9.537e-06, -8.4693e-08, 4.1007e-10),
    16: (0.0, -0.00038125, 1.0648e-05, -9.4641e-08, 4.6459e-10),
}  # fmt: skip


def rows(d2, d4, d9, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (12.4841, 2.95, 1.497),  # 1
        (107.1351, d2, None),
        (291.1124, 1.0648, 1.618),
        (23.6685, d4, None),
        (-20.9081, 0.9, 1.788),  # 5
        (30.8797, 0.2406, None),
        (0.0, 0.2576, None),
        (11.2006, 1.7272, 1.59551),
        (23.4895, d9, None),
        (10.0875, 3.45, 1.51633),  # 10
        (-10.151, 0.1, None),
        (-10.4155, 0.6426, 1.8044),
        (-20.5016, d13, None),
        (-10.1853, 4.1817, 1.84666),
        (-10.1307, 0.7029, None),  # 15
        (-9.9961, 1.8765, 1.6968),
        (-85.6799, d17, None),  # 17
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
