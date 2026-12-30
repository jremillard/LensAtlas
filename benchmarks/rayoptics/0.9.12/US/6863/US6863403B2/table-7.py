"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.5, 157.631 nm, table 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.631  # nm
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 4.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 2.61844e-11, 1.93771e-16, 8.38751e-22, 1.4613e-26),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 34.0, 1.559262),  # 1
    (0.0, 0.0, None),
    (0.0, 47.5563, 1.559262),
    (-146.835, 4.9586, None),
    (-120.689, 77.8, 1.559262),  # 5
    (-163.592, 1.5, None),
    (-546.71, 38.0, 1.559262),
    (-403.614, 1.5, None),
    (-2316.156, 38.0, 1.559262),
    (-3758.411, 302.6851, None),  # 10
    (-545.373, -302.6851, "mirror"),
    (-3758.411, -38.0, 1.559262),
    (-2316.156, -1.5, None),
    (-403.614, -38.0, 1.559262),
    (-546.71, -1.5, None),  # 15
    (-163.592, -77.8, 1.559262),
    (-120.689, -4.9586, None),
    (-146.835, -47.5563, 1.559262),
    (0.0, 0.0, None),
    (0.0, -34.0, 1.559262),  # 20
    (0.0, -4.0, None),  # 21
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
