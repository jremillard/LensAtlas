"""Zoom lens, 12 elements, 4.1 to 39 mm, f/1.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.2  # no value depends on it

POSITIONS = {  # d9, d19, d25, d27
    1: (35.406, 1.562, 3.572, 0.9983422),
    2: (9.625, 13.132, 2.687, 0.9888559),
    3: (1.0, 39.04, 0.5, 0.8980674),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -3.9384e-05, 5.2957e-07, -3.2631e-09, 1.4465e-11, -2.5998e-14),
    5: (0.0, -1.7338e-05, -1.3443e-07, -6.093e-09, 2.634e-10, -1.7886e-12),
    6: (0.0, -0.0001679, 1.3513e-06, 7.6036e-09, 0.0, 0.0),
    9: (0.0, 7.9814e-07, -6.4134e-07, -4.0076e-09, 3.5e-11, -4.9658e-13),
    11: (0.0, -6.0852e-05, -2.6264e-07, 2.1554e-09, 3.9938e-11, -1.3491e-12),
    18: (0.0, 2.7451e-05, 3.9292e-07, -1.5431e-09, 2.231e-10, 1.4701e-11),
    20: (0.0, -0.00052593, -3.0643e-05, 3.2031e-06, -8.8175e-08, 1.7534e-09),
    25: (0.0, 0.0005665, -5.4957e-07, 4.284e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d19, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (19.54, 1.0, 1.84705),  # 1
        (17.149, 0.1, None),
        (17.157, 0.6, 1.68195),
        (9.732, 6.776, None),
        (-115.208, 0.6, 1.48993),  # 5
        (24.661, 0.038, None),
        (25.372, 2.825, 1.7985),
        (-51.977, 0.8, 1.7545),
        (28.425, d9, None),
        (0.0, 0.0, None),  # 10
        (14.951, 1.948, 1.7545),
        (-78.641, 0.1, None),
        (9.719, 2.464, 1.7545),
        (211.455, 0.1, None),
        (65.249, 1.098, 1.84198),  # 15
        (6.886, 1.434, None),
        (23.48, 0.766, 1.595),
        (59.599, 0.297, None),
        (0.0, d19, None),
        (-8.196, 0.6, 1.60239),  # 20
        (14.305, 0.1, None),
        (12.891, 0.676, 1.7985),
        (16.509, 0.103, None),
        (16.873, 2.834, 1.7545),
        (-6.618, d25, None),  # 25
        (0.0, 3.4, 1.5168),
        (0.0, d27, None),  # 27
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
