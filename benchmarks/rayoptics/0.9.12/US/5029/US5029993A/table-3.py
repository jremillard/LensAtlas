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
    1: (-3.9269, -5.3664e-07, -1.3606e-09, -4.1492e-13, 4.0028e-16),
    2: (-3.5202, -5.7934e-07, -9.7981e-10, -3.152e-14, 3.5722e-16),
    5: (-9548.79, 7.0702e-07, -1.4524e-09, 2.665e-12, -1.5654e-15),
    6: (-11.365, 7.5329e-07, 2.5017e-09, -1.2457e-12, 3.0134e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (69.043, 9.0, 1.4936),  # 1
    (120.731, 21.896, None),
    (73.7529, 17.3, 1.62286),
    (-111.438, 22.758, None),
    (-6456.544, 4.012, 1.4936),  # 5
    (-149.016, 19.0, None),
    (-38.0291, 3.0, 1.5401),
    (0.0, 4.0, 1.41),
    (0.0, 11.28, 1.5401),  # 9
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
