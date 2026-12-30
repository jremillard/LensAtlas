"""Zoom lens, 8 elements, 6.62 to 32.09 mm, f/3.83 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d8, d14, d16
    1: (0.88, 13.63, 4.27, 3.21),
    2: (5.76, 6.8, 9.62, 3.14),
    3: (12.75, 1.53, 13.3, 2.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.089, 0.000180967, -1.6228e-07, 3.96691e-08, -7.98836e-10),
    6: (-0.296, -0.00018411, 1.36361e-07, 1.68053e-07, -1.07186e-09),
    10: (-1.073, -9.79726e-05, 1.50579e-06, 0.0, 0.0),
    11: (7.693, 0.00132858, 3.01907e-05, 2.1665e-08, 6.5441e-11),
    15: (-0.001, 4.02883e-05, 5.91976e-06, -1.61602e-07, 2.12392e-09),
}  # fmt: skip


def rows(d4, d8, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (23.457, 0.8, 1.84666),  # 1
        (14.154, 0.4, None),
        (15.271, 3.0, 1.7725),
        (-215.758, d4, None),
        (-23.097, 1.0, 1.80495),  # 5
        (5.348, 1.4, None),
        (8.58, 2.0, 1.92286),
        (18.871, d8, None),
        (0.0, 0.1, None),
        (5.766, 2.45, 1.58313),  # 10
        (-10.882, 0.1, None),
        (15.328, 1.44, 1.6968),
        (-15.328, 1.22, 1.68893),
        (4.089, d14, None),
        (14.324, 2.6, 1.52542),  # 15
        (-27.378, d16, None),
        (0.0, 0.5, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.43, None),  # 20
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
