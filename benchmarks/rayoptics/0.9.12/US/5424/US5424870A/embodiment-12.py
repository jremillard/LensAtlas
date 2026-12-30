"""Zoom lens, 8 elements, 36 to 101.9 mm, f/4.1 to 7.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (2.5, 13.726, 7.058924),
    2: (9.281, 7.281, 22.185666),
    3: (17.762, 2.188, 42.710215),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 2.3302e-06, 1.2235e-08, -1.154e-10, 6.1206e-13, -8.6584e-16),
    5: (0.0, -0.00010669, 6.5794e-08, -3.0297e-09, 1.5488e-11, -6.8127e-15),
    7: (0.0, 1.9502e-05, 1.968e-06, 1.7264e-08, 4.4428e-11, 1.5766e-13),
    10: (0.0, 1.5471e-05, -2.2086e-07, -8.5577e-09, 1.2778e-11, 1.2024e-13),
    11: (0.0, 3.2553e-05, -4.55e-07, 9.8117e-09, -9.6691e-11, 4.5863e-13),
    13: (0.0, 5.1933e-05, 1.3297e-07, 3.0177e-09, -1.8782e-11, 1.3524e-13),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (45.249, 1.4, 1.84666),  # 1
        (34.554, 0.6, None),
        (19.472, 4.8, 1.4931),
        (111.288, d4, None),
        (159.975, 1.563, 1.72),  # 5
        (9.346, 1.875, 1.67339),
        (14.707, 3.188, None),
        (23.35, 1.438, 1.8335),
        (16.949, 4.8, 1.51728),
        (-10.609, d10, None),  # 10
        (-45.439, 3.8, 1.84666),
        (-29.178, 3.45, None),
        (-11.467, 1.4, 1.6968),
        (-602.199, d14, None),  # 14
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
