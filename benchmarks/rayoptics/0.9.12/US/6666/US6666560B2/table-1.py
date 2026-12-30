"""Lithography system of five mirrors, 13.4 nm, NA 0.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it
DISTANCE = 902.154193  # of the object

ASPHERES = {  # surface: K, A4, A6
    1: (13.698174, -9.80142e-13, 5.05963e-18),
    2: (-0.598169, -9.39052e-11, -2.73338e-17),
    3: (0.018346, -9.63953e-15, 4.92903e-21),
    4: (8.742637, 4.15121e-12, 9.61766e-18),
    5: (0.587487, 1.46782e-11, 9.59098e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-5915.34525, -800.0, "mirror"),  # 1
    (-996.75482, 1616.391833, "mirror"),
    (-2431.7408, -2000.0, "mirror"),
    (-1764.65336, 503.406661, "mirror"),
    (-1010.36328, -552.846727, "mirror"),  # 5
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
