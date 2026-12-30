"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.34, table 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 365.0  # nm
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 4.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 5.62079e-09, -8.54818e-13, 1.44651e-17, 2.67969e-22, -1.11101e-26),
    5: (0.0, 4.25458e-09, -7.21928e-13, 1.1396e-17, 2.37441e-22, -1.14963e-26),
    9: (0.0, -9.1011e-14, 2.03484e-19, 3.05353e-24, -7.57515e-30, 0.0),
    13: (0.0, 4.25458e-09, -7.21928e-13, 1.1396e-17, 2.37441e-22, -1.14963e-26),
    14: (0.0, 5.62079e-09, -8.54818e-13, 1.44651e-17, 2.67969e-22, -1.11101e-26),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 80.0, 1.627429),  # 1
    (0.0, 0.0, None),
    (0.0, 57.0, 1.535742),
    (-165.827, 1.0, None),
    (-165.329, 159.0, 1.636044),  # 5
    (-331.239, 0.0, None),
    (-331.239, 85.0, 1.535742),
    (-365.061, 814.0015, None),
    (-1207.011, -814.0015, "mirror"),
    (-365.061, -85.0, 1.535742),  # 10
    (-331.239, 0.0, None),
    (-331.239, -159.0, 1.636044),
    (-165.329, -1.0, None),
    (-165.827, -57.0, 1.535742),
    (0.0, 0.0, None),  # 15
    (0.0, -80.0, 1.627429),
    (0.0, -4.0, None),  # 17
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
