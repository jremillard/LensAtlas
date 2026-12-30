"""Lithography system of four mirrors, 13.4 nm, embodiment 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it
DISTANCE = 749.589157  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (13.341496, 7.39963e-10, 3.1348e-14, -6.23481e-19, 1.131e-23),
    2: (0.0, -1.58741e-09, 4.20408e-14, -2.75394e-18, 6.88212e-23),
    3: (1.860936, 1.0707e-09, 1.27023e-13, -4.45474e-17, 9.65151e-21),
    5: (0.158756, -4.37704e-11, -1.24911e-16, 2.16088e-21, -7.98299e-26),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1014.67649, -100.710099, "mirror"),  # 1
    (0.0, 167.308966, "mirror"),
    (354.6471, -148.155383, "mirror"),
    (0.0, -265.558278, None),
    (533.67214, 468.91176, "mirror"),  # 5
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
