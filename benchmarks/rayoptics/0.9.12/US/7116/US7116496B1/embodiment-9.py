"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.365, table 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 365.0  # nm
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 11.5085  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 3.47004e-09, 7.72901e-14, 1.6275e-18, 9.06117e-23, 2.40527e-27),
    7: (0.0, 2.97392e-09, 7.94839e-14, 1.77849e-18, 9.53056e-23, 2.75133e-27),
    9: (0.0, 6.65017e-13, 1.71571e-18, 3.99957e-24, 0.0, 0.0),
    11: (0.0, 2.97392e-09, 7.94839e-14, 1.77849e-18, 9.53056e-23, 2.75133e-27),
    12: (0.0, 3.47004e-09, 7.72901e-14, 1.6275e-18, 9.06117e-23, 2.40527e-27),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 80.0, 1.627429),  # 1
    (0.0, 0.0, None),
    (0.0, 47.0, 1.535742),
    (-174.629, 0.0, None),
    (-174.629, 41.369, 1.636044),  # 5
    (-335.714, 4.8062, None),
    (-321.463, 186.1886, 1.559597),
    (-353.645, 829.1278, None),
    (-1206.872, -829.1278, "mirror"),
    (-353.645, -186.1886, 1.559597),  # 10
    (-321.463, -4.8062, None),
    (-335.714, -41.369, 1.636044),
    (-174.629, 0.0, None),
    (-174.629, -47.0, 1.535742),
    (0.0, 0.0, None),  # 15
    (0.0, -80.0, 1.627429),
    (0.0, -11.5085, None),  # 17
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
