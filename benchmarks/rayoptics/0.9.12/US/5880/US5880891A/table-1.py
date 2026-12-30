"""Lithography lens with a concave mirror, 193 nm, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.3  # nm
STOP = 21
EPD = 1.0  # no value depends on it
DISTANCE = 111.81  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    21: (0.0, 1.75861e-10, 2.67922e-14, 1.74598e-18, -6.06697e-23, 7.69485e-27),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (571.3, 25.84, 1.560326),  # 1
    (-220.45, 17.32, None),
    (-215.16, 12.41, 1.560326),
    (762.94, 114.98, None),
    (0.0, 100.0, None),  # 5
    (326.54, 30.46, 1.560326),
    (-15991.4, 1.08, None),
    (295.05, 18.88, 1.560326),
    (166.26, 39.75, None),
    (197.82, 37.8, 1.560326),  # 10
    (1373.9, 48.16, None),
    (-407.42, 23.18, 1.560326),
    (-328.4, 18.07, None),
    (420.97, 13.36, 1.560326),
    (143.03, 38.46, None),  # 15
    (0.0, 100.47, 1.560326),
    (0.0, 87.21, 1.560326),
    (0.0, 2.04, None),
    (0.0, 5.1, 1.560326),
    (0.0, 15.77, None),  # 20
    (-365.14, -15.77, "mirror"),
    (0.0, -5.1, 1.560326),
    (0.0, -2.04, None),
    (0.0, -174.42, 1.560326),
    (0.0, -1.02, None),  # 25
    (-219.5, -16.42, 1.560326),
    (1096.48, -0.76, None),
    (-126.12, -11.66, 1.560326),
    (-165.0, -0.76, None),
    (-105.25, -25.65, 1.560326),  # 30
    (-85.75, -4.38, None),
    (-153.52, -9.69, 1.560326),
    (-3048.63, -0.51, None),
    (-177.01, -7.06, 1.560326),
    (-98.28, -1.29, None),  # 35
    (-112.73, -14.71, 1.560326),
    (-597.26, -4.306271, None),  # 37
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
