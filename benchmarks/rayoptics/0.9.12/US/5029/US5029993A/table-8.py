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
    1: (-4.6508, -1.6176e-06, -3.367e-09, 2.5887e-12, -5.5889e-16),
    2: (2.2709, -1.6139e-06, -2.5776e-09, 2.6319e-12, -5.852e-16),
    5: (-156.527, 1.3274e-06, 2.1805e-10, -2.2953e-13, 3.2074e-17),
    6: (-34.167, -7.2389e-08, 1.5732e-09, -9.1082e-13, 1.2742e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (91.375, 7.049, 1.4936),  # 1
    (136.144, 18.453, None),
    (79.961, 17.3, 1.59096),
    (-104.859, 24.496, None),
    (246.48, 8.012, 1.4936),  # 5
    (-182.659, 22.6, None),
    (-40.024, 3.0, 1.62325),
    (-100.0, 2.0, 1.41),
    (0.0, 13.8, 1.5401),  # 9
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
