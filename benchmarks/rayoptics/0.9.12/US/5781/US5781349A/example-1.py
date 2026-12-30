"""Projection lens, 14 elements, 157.87 to 192.6 mm, f/4 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d29, d30
    1: (57.95, 0.0, 352.9891),
    2: (46.31, 27.84, 353.0031),
    3: (36.77, 55.69, 353.0053),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (2.685, 1.253e-07, 1.606e-12, 2.028e-15, 7.11e-19, 6.075e-23),
    29: (-0.7655, 4.285e-08, -5.103e-12, 4.415e-15, -8.951e-19, 2.351e-23),
}  # fmt: skip


def rows(d12, d29, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (143.89, 7.2, 1.62299),  # 1
        (79.13, 13.38, None),
        (135.13, 15.05, 1.51633),
        (1080.05, 9.99, None),
        (137.45, 6.0, 1.60311),  # 5
        (60.03, 47.47, None),
        (274.48, 3.7, 1.60311),
        (135.78, 15.06, None),
        (-79.45, 3.5, 1.7725),
        (-464.61, 0.53, None),  # 10
        (393.54, 8.25, 1.6727),
        (-131.56, d12, None),
        (0.0, 1.0, None),
        (236.75, 11.0, 1.51823),
        (-236.75, 10.15, None),  # 15
        (-90.46, 4.4, 1.7859),
        (-131.01, 18.81, None),
        (256.5, 15.05, 1.51823),
        (-148.42, 29.47, None),
        (-175.61, 5.7, 1.7725),  # 20
        (175.61, 2.75, None),
        (170.6, 12.65, 1.497),
        (-257.52, 0.2, None),
        (-911.49, 4.7, 1.834),
        (236.68, 1.48, None),  # 25
        (356.29, 9.75, 1.497),
        (-258.75, 0.2, None),
        (478.09, 13.0, 1.48749),
        (-150.0, d29, None),
        (0.0, d30, None),  # 30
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
