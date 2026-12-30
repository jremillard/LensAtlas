"""Lithography system of four mirrors, 14 nm, NA 0.08, table IV. RayOptics 0.9.12.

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
    1: (0.0, -8.1069e-11, 1.3359e-15, -2.8081e-20, 2.7194e-25),
    2: (0.0, -1.0457e-10, 1.1621e-14, -5.8336e-19, 1.3643e-23),
    3: (0.0, 7.973e-09, 5.7211e-13, -3.326e-16, 1.1216e-19),
    4: (0.0, 1.0437e-10, 8.0181e-16, -1.1665e-20, -1.453e-24),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1364.17153, -205.01032, "mirror"),  # 1
    (-21003.0, 275.74878, "mirror"),
    (387.13004, -405.3808, "mirror"),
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
