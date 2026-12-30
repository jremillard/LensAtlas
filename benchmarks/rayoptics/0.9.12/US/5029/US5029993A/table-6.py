"""Projection lens for a television tube, wide angle, F/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 701.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-3.5246, -1.4882e-06, -3.3451e-09, 2.5818e-12, -5.5038e-16),
    2: (2.6171, -1.4875e-06, -2.6763e-09, 2.6856e-12, -6.0086e-16),
    5: (-254.18, 6.5455e-07, -3.3198e-10, 8.257e-13, -3.5901e-16),
    6: (-8.0572, 1.0179e-06, 7.8019e-10, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (89.5209, 7.049, 1.4936),  # 1
    (144.387, 21.124, None),
    (75.429, 18.3, 1.59096),
    (-114.739, 21.392, None),
    (795.357, 6.012, 1.4936),  # 5
    (-155.305, 25.6, None),
    (-38.854, 3.0, 1.51827),
    (-100.0, 1.939, 1.41),
    (0.0, 13.3, 1.5401),  # 9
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["focus"] = None  # this program cannot calculate it
print(json.dumps(out))
