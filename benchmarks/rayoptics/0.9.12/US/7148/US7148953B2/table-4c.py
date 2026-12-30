"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.4, table 4C. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 404.7  # nm
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 3.1851  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -1.30859e-13, 1.80058e-18, -1.85958e-23, 1.90809e-28),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 50.0, 1.572767),  # 1
    (0.0, 0.0, None),
    (0.0, 50.0, 1.469613),
    (-100.296, 0.0, None),
    (-100.296, 76.2256, 1.550548),  # 5
    (-194.4, 0.0, None),
    (-194.4, 62.7286, 1.606691),
    (-238.899, 657.861, None),
    (-899.889, -657.861, "mirror"),
    (-238.899, -62.7286, 1.606691),  # 10
    (-194.4, 0.0, None),
    (-194.4, -76.2256, 1.550548),
    (-100.296, 0.0, None),
    (-100.296, -50.0, 1.469613),
    (0.0, 0.0, None),  # 15
    (0.0, -50.0, 1.572767),
    (0.0, -3.1851, None),  # 17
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
