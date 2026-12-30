"""Projection lens for a television tube, 74.8 mm, F/0.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 764.6548  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -9.4237e-07, -5.4767e-10, 4.4764e-14, 1.575e-17, 2.922e-21, 4.2365e-24),
    2: (0.0, -3.42e-07, -1.7914e-11, -6.4461e-13, 1.1749e-15, -6.5621e-19, 1.2916e-22),
    3: (0.0, 1.2097e-06, 8.3622e-10, -8.881e-14, 1.4333e-17, -1.504e-20, -3.6486e-23),
    4: (0.0, 1.8497e-06, 2.6152e-10, 4.1623e-13, -3.0301e-16, -4.8279e-20, 2.1159e-23),
    7: (0.0, 1.7496e-06, 7.201e-10, -2.4935e-13, 2.4966e-17, 1.0414e-19, -2.1502e-23),
    8: (0.0, 4.6071e-07, 3.2424e-10, 2.189e-13, -1.28e-16, 1.763e-20, 2.0723e-24),
    9: (0.0, -1.2725e-06, -4.2816e-09, 1.0264e-11, -1.5215e-14, 1.0957e-17, -2.7302e-21),
    10: (0.0, -1.0439e-06, 1.7912e-09, -5.7694e-12, 8.9055e-15, -6.8118e-18, 2.4464e-21),
    11: (0.0, -6.614e-06, 1.5058e-08, -2.8025e-11, 2.7886e-14, -1.3928e-17, 2.4787e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (86.9832, 8.0, 1.59495),  # 1
    (109.398, 12.46327, None),
    (-95.4922, 8.0, 1.49354),
    (-101.8439, 1.0, None),
    (75.6, 20.0, 1.64129),  # 5
    (-550.0, 1.0, None),
    (230.0433, 13.0, 1.49354),
    (-819.8896, 10.83765, None),
    (42826.0128, 8.0, 1.53111),
    (-123.6317, 25.43539, None),  # 10
    (-43.9737, 4.0, 1.53111),
    (-42.7, 9.0, 1.433),
    (0.0, 14.6, 1.566),
    (-350.0, -0.00012, None),  # 14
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
