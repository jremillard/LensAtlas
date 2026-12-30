"""Lithography system of four mirrors, 13.4 nm, NA 0.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 726.688  # of the object

ASPHERES = {  # surface: K, A6, A8, A10
    1: (-13.4707, 9.01583e-16, -5.05445e-20, 3.95161e-25),
    2: (-0.5174, -2.8212e-17, -1.39503e-21, 7.55667e-27),
    3: (0.4079, 4.38938e-15, 0.0, 0.0),
    4: (0.1556, 3.89015e-16, -1.10815e-20, 4.03012e-25),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1824.0, -631.705, "mirror"),  # 1
    (1023.6, 530.859078, "mirror"),
    (368.175, -218.256865, "mirror"),
    (439.834, 382.841399, "mirror"),  # 4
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
                coefs=[0.0, 0.0, *terms],  # starts with r^2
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
