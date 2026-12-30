"""Projection lens for a television tube, 74.91 mm, F/0.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 765.4657  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -9.5997e-07, -5.501e-10, 4.5017e-14, 1.6289e-17, 3.2925e-21, 4.4717e-24),
    2: (0.0, -3.5703e-07, -5.5422e-12, -6.4788e-13, 1.1737e-15, -6.5545e-19, 1.3011e-22),
    3: (0.0, 1.1949e-06, 8.2429e-10, -8.8718e-14, 1.4705e-17, -1.5112e-20, -3.652e-23),
    4: (0.0, 1.8222e-06, 2.6373e-10, 4.1227e-13, -3.0488e-16, -4.8246e-20, 2.1686e-23),
    7: (0.0, 1.7833e-06, 6.8168e-10, -2.5311e-13, 2.813e-17, 1.0473e-19, -2.5513e-23),
    8: (0.0, 5.2401e-07, 3.4767e-10, 1.9931e-13, -1.4249e-16, 2.0854e-20, 1.4086e-23),
    9: (0.0, -1.2382e-06, -4.2678e-09, 1.0285e-11, -1.5206e-14, 1.0972e-17, -2.7159e-21),
    10: (0.0, -1.065e-06, 1.8082e-09, -5.7506e-12, 8.9174e-15, -6.8123e-18, 2.4529e-21),
    11: (0.0, -6.5454e-06, 1.4728e-08, -2.7786e-11, 2.7865e-14, -1.3998e-17, 2.531e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (86.6434, 8.0, 1.59495),  # 1
    (111.9535, 12.30686, None),
    (-94.8971, 8.0, 1.49354),
    (-100.3526, 1.0, None),
    (75.6, 19.0, 1.64129),  # 5
    (-550.0, 1.0, None),
    (268.7314, 13.0, 1.49354),
    (-892.9786, 10.81457, None),
    (-3442.9641, 8.0, 1.53111),
    (-115.4714, 25.803, None),  # 10
    (-44.7422, 4.0, 1.53111),
    (-42.7, 9.0, 1.433),
    (0.0, 14.6, 1.566),
    (-350.0, -0.00025, None),  # 14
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
