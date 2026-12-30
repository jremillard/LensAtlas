"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.4, table 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 404.7  # nm
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 4.2347  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -1.50626e-12, -3.53983e-19, -7.98769e-24, 1.0354e-28),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 85.0, 1.605292),  # 1
    (0.0, 0.0, None),
    (0.0, 27.5, 1.476243),
    (-104.213, 0.0, None),
    (-104.213, 74.0, 1.569049),  # 5
    (-182.614, 2.5, None),
    (-172.827, 55.9368, 1.606668),
    (-222.705, 650.829, None),
    (-900.612, -650.829, "mirror"),
    (-222.705, -55.9368, 1.606668),  # 10
    (-172.827, -2.5, None),
    (-182.614, -74.0, 1.569049),
    (-104.213, 0.0, None),
    (-104.213, -27.5, 1.476243),
    (0.0, 0.0, None),  # 15
    (0.0, -85.0, 1.605292),
    (0.0, -4.2347, None),  # 17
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
