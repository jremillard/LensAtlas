"""Zoom lens, 14 elements, 22.5 to 214.92 mm, f/4.6 to 7.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d23, d27
    1: (0.685, 14.541, 5.2, 3.678, 17.9995),
    2: (20.425, 6.992, 2.775, 2.065, 39.83554),
    3: (34.113, 0.64, 2.3, 1.0, 69.04264),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 8.36453e-06, 6.73531e-08, -1.05661e-09, 5.12762e-12, 8.8135e-16),
    19: (0.0, -3.99859e-05, 2.1782e-07, 9.5114e-10, -2.03856e-11, -2.99746e-13),
    20: (0.0, 7.72246e-05, 7.21832e-07, 5.10686e-09, 4.23894e-11, -7.30888e-13),
    24: (0.0, -4.56529e-05, -5.15301e-07, -5.28456e-09, 4.14593e-11, -7.13542e-13),
    25: (0.0, -3.44389e-05, -5.29349e-07, 5.01134e-10, -4.32657e-11, -2.00279e-15),
}  # fmt: skip


def rows(d5, d13, d20, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (60.911, 0.96, 1.8335),  # 1
        (46.992, 7.455, 1.4931),
        (-1095.638, 0.1, None),
        (37.5, 4.594, 1.4931),
        (74.197, d5, None),  # 5
        (37.598, 0.96, 1.7725),
        (12.53, 5.895, None),
        (-31.071, 0.96, 1.7725),
        (123.107, 0.1, None),
        (24.579, 2.304, 1.8335),  # 10
        (-116.103, 2.03, None),
        (-18.519, 0.96, 1.7545),
        (219.304, d13, None),
        (0.0, 0.1, None),
        (14.486, 3.42, 1.4931),  # 15
        (-52.186, 0.1, None),
        (11.999, 2.255, 1.4931),
        (29.718, 1.636, None),
        (66.111, 1.912, 1.834),
        (16.132, d20, None),  # 20
        (25.231, 2.955, 1.48749),
        (-18.088, 2.0, 1.8335),
        (-32.687, d23, None),
        (-64.281, 2.804, 1.84666),
        (-23.387, 3.437, None),  # 25
        (-15.978, 0.96, 1.7545),
        (-124.076, d27, None),  # 27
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
