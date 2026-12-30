"""Lithography system of four mirrors, 14 nm, NA 0.1, table II. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 892.51141  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -4.7349e-11, -1.5779e-16, 4.3699e-21, -6.4418e-26),
    2: (0.0, -8.1042e-12, 1.2909e-15, -5.875e-20, 9.9111e-25),
    3: (0.0, 8.2061e-09, 1.7742e-13, -1.1298e-17, 0.0),
    4: (0.0, 1.0486e-10, 5.8904e-16, -3.7953e-21, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1372.10112, -204.91448, "mirror"),  # 1
    (-25649.0, 275.72702, "mirror"),
    (386.49655, -405.3808, "mirror"),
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
