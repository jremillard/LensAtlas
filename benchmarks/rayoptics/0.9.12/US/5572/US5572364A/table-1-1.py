"""Projection television lens with 6 lenses, two of them plastic, for a curved tube, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 652.93  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.528055, -1.52133e-07, -1.57891e-09, 8.39748e-13, -8.703e-17),
    4: (-0.789001, 5.21906e-07, -6.95622e-10, 3.55554e-13, 1.96557e-16),
    9: (4.919555, -8.78384e-07, 1.63899e-09, 2.79492e-12, -1.81699e-15),
    10: (-3.348428, -1.349e-07, 1.3107e-09, 3.18671e-12, -1.27421e-15),
    11: (0.414488, -4.09798e-06, 7.9301e-09, -8.29132e-12, 3.42808e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (461.24, 5.0, 1.62443),  # 1
    (170.0, 5.51, None),
    (63.95, 6.0, 1.49425),
    (101.48, 19.63, None),
    (59.88, 13.24, 1.59161),  # 5
    (17721.89, 7.68, None),
    (289.45, 7.49, 1.59161),
    (-175.78, 9.99, None),
    (-124.26, 6.0, 1.49425),
    (-69.23, 26.45, None),  # 10
    (-41.35, 3.77, 1.62443),
    (-44.77, 7.1, 1.42601),
    (0.0, 14.1, 1.5398),
    (-350.0, 0.0, None),  # 14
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
out["magnification"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
