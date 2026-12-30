"""Zoom lens, 8 elements, 5.0531 to 14.559 mm, f/2.8571 to 4.3824. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d8, d9, d14, d16, d21
    1: (1.39683, 6.5226, 6.17797, 1.99996, 1.49982, 1.20004),
    2: (3.62796, 4.28823, 3.16502, 5.00758, 1.5007, 1.20279),
    3: (6.5203, 1.39914, 1.39955, 6.78212, 1.4961, 1.19989),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0005191, -3.7399e-06, 2.0145e-08),
    3: (0.0, -0.00044104, -3.3553e-06, 5.4885e-09),
    5: (0.0, 3.4042e-05, 6.7454e-05, -3.4996e-06),
    6: (0.0, -0.0028172, 0.00013308, -1.9143e-05),
    10: (0.0, -0.00023186, -2.1538e-06, 7.9488e-07),
    11: (0.0, 0.00026973, 1.5248e-05, 3.1261e-07),
}  # fmt: skip


def rows(d4, d8, d9, d14, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (-11.7854, 10.5, 1.58423),  # 1
        (0.0, 0.165, None),
        (7.8008, 3.0, 1.56907),
        (-49.142, d4, None),
        (-9.3686, 0.8, 1.8061),  # 5
        (3.8996, 0.5, None),
        (6.3672, 2.1, 1.80518),
        (-47.8945, d8, None),
        (0.0, d9, None),
        (10.2138, 6.2294, 1.6935),  # 10
        (-10.9309, 0.165, None),
        (8.6046, 2.09, 1.58913),
        (-99.9521, 0.66, 1.84666),
        (5.1954, d14, None),
        (7.1426, 2.0, 1.51633),  # 15
        (29.6189, d16, None),
        (0.0, 1.32, 1.51633),
        (0.0, 1.4795, 1.54771),
        (0.0, 0.33, None),
        (0.0, 0.825, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
