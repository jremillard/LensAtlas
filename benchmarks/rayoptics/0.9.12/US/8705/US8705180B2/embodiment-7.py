"""Zoom lens, 11 elements, 16.146 to 53.852 mm, f/3.61 to 5.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.81  # no value depends on it

POSITIONS = {  # d3, d9, d11, d17, d21, d25
    1: (1.00003, 3.56892, 18.19944, 7.23212, 26.76503, 0.500013),
    2: (10.81399, 3.23901, 7.95884, 3.3355, 39.32439, 0.500029),
    3: (27.00555, 4.21342, 2.50002, 1.65001, 52.06792, 0.500049),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.46877e-05, -1.27443e-06, 1.11921e-08, -4.40045e-11),
    7: (0.0, 6.8617e-06, -1.34447e-06, 1.13537e-08, -4.81564e-11),
    13: (0.0, -1.2513e-06, -4.84014e-08, 5.40686e-09, -2.062e-10),
    14: (0.0, 2.71708e-05, -2.3373e-07, 9.93932e-09, -2.54318e-10),
    18: (-0.65075, -1.90482e-05, -3.34777e-08, -1.71693e-09, -5.56274e-12),
    19: (-0.20854, 3.63343e-05, 2.45318e-08, -2.95008e-09, 0.0),
}  # fmt: skip


def rows(d3, d9, d11, d17, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (53.02258, 1.31, 1.84666),  # 1
        (35.94362, 5.46329, 1.7725),
        (188.67998, d3, None),
        (54.87412, 0.95512, 2.001),
        (10.79646, 6.44587, None),  # 5
        (-51.91885, 0.8, 1.7432),
        (40.63394, 1.06371, None),
        (31.38598, 4.08243, 1.84666),
        (-31.38598, d9, None),
        (-23.00149, 0.8, 1.6516),  # 10
        (-97.40089, d11, None),
        (0.0, 1.39999, None),
        (19.57334, 3.29549, 1.51633),
        (-25.26589, 0.1, None),
        (19.46405, 3.89071, 1.51742),  # 15
        (-19.46405, 1.40519, 1.834),
        (19.46405, d17, None),
        (19.69818, 5.6, 1.58913),
        (-22.10614, 0.1, None),
        (38.97349, 0.80019, 1.90366),  # 20
        (15.14672, d21, None),
        (0.0, 0.7, 1.5377),
        (0.0, 1.5, None),
        (0.0, 0.7, 1.5),
        (0.0, d25, None),  # 25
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
