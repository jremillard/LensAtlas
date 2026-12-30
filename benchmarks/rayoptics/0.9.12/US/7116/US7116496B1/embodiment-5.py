"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.34, table 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 365.0  # nm
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 4.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 5.46967e-09, -8.10529e-13, 1.87242e-17, -1.05341e-22, 9.94673e-27),
    5: (0.0, 4.20887e-09, -6.82822e-13, 1.52374e-17, -8.77226e-23, 7.18721e-27),
    9: (0.0, 3.8396e-14, 3.24431e-19, 2.56074e-24, -3.42429e-30, 0.0),
    13: (0.0, 4.20887e-09, -6.82822e-13, 1.52374e-17, -8.77226e-23, 7.18721e-27),
    14: (0.0, 5.46967e-09, -8.10529e-13, 1.87242e-17, -1.05341e-22, 9.94673e-27),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 80.0, 1.612609),  # 1
    (0.0, 0.0, None),
    (0.0, 60.0, 1.535742),
    (-169.0, 1.0, None),
    (-168.308, 159.0, 1.636044),  # 5
    (-328.667, 0.0, None),
    (-328.667, 85.0, 1.474541),
    (-369.295, 811.001, None),
    (-1205.019, -811.001, "mirror"),
    (-369.295, -85.0, 1.474541),  # 10
    (-328.667, 0.0, None),
    (-328.667, -159.0, 1.636044),
    (-168.308, -1.0, None),
    (-169.0, -60.0, 1.535742),
    (0.0, 0.0, None),  # 15
    (0.0, -80.0, 1.612609),
    (0.0, -4.0, None),  # 17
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
