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
    1: (-3.7652, -5.2558e-07, -1.3265e-09, -2.8979e-13, 3.1657e-16),
    2: (-3.748, -4.5675e-07, -9.1198e-10, -1.3062e-13, 3.4793e-16),
    5: (-4555.89, 1.4793e-06, -1.8907e-09, 1.8922e-12, -5.3263e-16),
    6: (-37.727, 3.6028e-07, 8.2319e-10, 1.7245e-14, 1.8408e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (70.4536, 9.745, 1.4936),  # 1
    (100.427, 19.175, None),
    (74.577, 17.3, 1.5909),
    (-113.749, 23.66, None),
    (633.047, 5.012, 1.4936),  # 5
    (-155.56, 23.0, None),
    (-38.221, 3.0, 1.51827),
    (-100.0, 4.2, 1.41),
    (0.0, 12.4, 1.5401),  # 9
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
