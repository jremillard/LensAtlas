"""Zoom lens, 13 elements, 29.098 to 175.502 mm, f/4.33 to 13.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d12, d19, d24
    1: (2.0, 2.6224, 7.4849, 7.798054),
    2: (9.74, 1.0617, 4.409, 22.978635),
    3: (12.3486, 0.77, 2.2023, 78.101232),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 6.5267e-06, -5.999e-09, -7.064e-10, 7.4473e-12),
    6: (0.0, -5.3474e-06, -4.8261e-09, -1.718e-09, 1.3001e-11),
    10: (0.0, 6.7086e-05, -3.494e-06, 2.0284e-07, -5.8999e-09),
    13: (0.0, -0.00029921, -1.6271e-06, -2.6192e-07, -1.0094e-09),
    16: (0.0, 0.00038418, -8.7877e-07, -2.5688e-07, 4.5783e-09),
    19: (0.0, 6.5781e-05, 1.6308e-07, 3.3452e-08, -5.3648e-10),
    20: (0.0, 0.00044479, -1.209e-06, -5.4574e-12, -9.2936e-11),
    23: (0.0, -0.00011586, 7.7442e-07, -6.212e-09, 1.9423e-10),
}  # fmt: skip


def rows(d7, d12, d19, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (-54.7483, 1.55, 1.456),  # 1
        (-25.382, 0.1, None),
        (-27.9942, 0.65, 1.801),
        (737.0046, 1.55, 1.57099),
        (-58.8812, 0.1, None),  # 5
        (13.6043, 2.4847, 1.51823),
        (89.7212, d7, None),
        (-38.984, 1.0, 1.788),
        (8.5653, 0.4116, None),
        (9.7826, 1.6941, 1.80518),  # 10
        (36.5623, 1.4008, None),
        (0.0, d12, None),
        (15.095, 1.0, 1.6668),
        (19.6307, 0.3933, None),
        (15.7981, 3.25, 1.497),  # 15
        (-7.4752, 0.1, None),
        (-11.8415, 1.0, 1.801),
        (26.8643, 3.2754, 1.53996),
        (-8.6669, d19, None),
        (-8.5087, 1.0, 1.788),  # 20
        (-22.9097, 3.6156, 1.84666),
        (-10.2703, 0.7869, None),
        (-9.7278, 1.2, 1.788),
        (149.5326, d24, None),  # 24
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
