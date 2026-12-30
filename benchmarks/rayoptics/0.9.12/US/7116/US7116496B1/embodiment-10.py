"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.5, table 10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 365.0  # nm
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 5.5  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 2.70077e-09, 1.82932e-14, -5.29905e-20, 2.0671e-23, -1.83423e-28),
    7: (0.0, 2.07134e-09, 1.5002e-14, -3.86833e-20, 1.67858e-23, -1.55791e-28),
    9: (0.0, -6.07519e-13, -2.81197e-19, 2.59956e-25, 0.0, 0.0),
    11: (0.0, 2.07134e-09, 1.5002e-14, -3.86833e-20, 1.67858e-23, -1.55791e-28),
    12: (0.0, 2.70077e-09, 1.82932e-14, -5.29905e-20, 2.0671e-23, -1.83423e-28),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 100.0, 1.627429),  # 1
    (0.0, 0.0, None),
    (0.0, 53.7328, 1.474541),
    (-183.807, 0.0, None),
    (-183.807, 34.1225, 1.602174),  # 5
    (-387.935, 10.33, None),
    (-386.276, 165.1499, 1.579311),
    (-355.356, 951.1648, None),
    (-1319.027, -951.1648, "mirror"),
    (-355.356, -165.1499, 1.579311),  # 10
    (-386.276, -10.33, None),
    (-387.935, -34.1225, 1.602174),
    (-183.807, 0.0, None),
    (-183.807, -53.7328, 1.474541),
    (0.0, 0.0, None),  # 15
    (0.0, -100.0, 1.627429),
    (0.0, -5.5, None),  # 17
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
