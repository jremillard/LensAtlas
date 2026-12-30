"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.26, table 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 365.0  # nm
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 4.1391  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 3.60684e-10, -1.35154e-14, 5.07503e-19, -6.06762e-23),
    6: (0.0, -1.89903e-11, 7.27523e-16, -2.41462e-21, -7.65323e-26),
    7: (0.0, -5.58053e-13, -7.98974e-19, 1.54865e-23, -1.37639e-28),
    8: (0.0, -1.89903e-11, 7.27523e-16, -2.41462e-21, -7.65323e-26),
    10: (0.0, 3.60684e-10, -1.35154e-14, 5.07503e-19, -6.06762e-23),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 80.0, 1.627429),  # 1
    (0.0, 0.0, None),
    (0.0, 81.0, 1.474541),
    (-157.59, 1.0, None),
    (-157.192, 179.5, 1.579311),  # 5
    (-327.055, 854.3609, None),
    (-1201.392, -854.3609, "mirror"),
    (-327.055, -179.5, 1.579311),
    (-157.192, -1.0, None),
    (-157.59, -81.0, 1.474541),  # 10
    (0.0, 0.0, None),
    (0.0, -80.0, 1.627429),
    (0.0, -4.1391, None),  # 13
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
