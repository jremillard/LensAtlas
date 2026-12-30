"""Lithography system of four mirrors, 13.4 nm, embodiment 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it
DISTANCE = 869.53113  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (13.089322, 1.27693e-09, 2.05777e-14, -1.98839e-19, 6.22395e-24),
    2: (0.0, -8.03869e-10, 1.41387e-14, -9.00942e-19, 2.24193e-23),
    3: (1.782655, 8.26238e-10, 1.16059e-13, -4.26916e-17, 9.28237e-21),
    5: (0.163145, -3.88006e-11, -1.05721e-16, 3.17343e-21, -1.23072e-25),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-991.30343, -106.493198, "mirror"),  # 1
    (0.0, 178.870735, "mirror"),
    (352.78285, -142.50534, "mirror"),
    (0.0, -266.696202, None),
    (535.95966, 465.96253, "mirror"),  # 5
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
