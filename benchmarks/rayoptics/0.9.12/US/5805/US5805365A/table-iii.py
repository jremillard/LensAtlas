"""Lithography system of four mirrors, 14 nm, NA 0.1, table III. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 892.55498  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.1662e-11, -1.0687e-16, 9.064e-21, -1.7143e-25),
    2: (0.0, -2.3473e-11, 2.2376e-15, -2.8488e-20, -1.6903e-24),
    3: (0.0, 8.1292e-09, 3.3199e-13, -1.4574e-16, 4.6711e-20),
    4: (0.0, 1.0401e-10, 9.6063e-16, -7.4783e-20, 5.1145e-24),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1369.43678, -205.01032, "mirror"),  # 1
    (-23863.0, 275.74878, "mirror"),
    (386.7155, -405.3808, "mirror"),
    (521.7809, 455.3808, "mirror"),  # 4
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
