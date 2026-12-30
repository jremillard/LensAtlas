"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.4, table 4B. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 404.7  # nm
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 3.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 2.47539e-14, 1.58381e-18, -7.24502e-24, 1.04881e-28),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 50.0, 1.555277),  # 1
    (0.0, 0.0, None),
    (0.0, 49.75, 1.469613),
    (-100.736, 0.0, None),
    (-100.736, 81.055, 1.550548),  # 5
    (-196.221, 0.0, None),
    (-196.221, 58.0, 1.606691),
    (-239.346, 658.1974, None),
    (-900.012, -658.1974, "mirror"),
    (-239.346, -58.0, 1.606691),  # 10
    (-196.221, 0.0, None),
    (-196.221, -81.055, 1.550548),
    (-100.736, 0.0, None),
    (-100.736, -49.75, 1.469613),
    (0.0, 0.0, None),  # 15
    (0.0, -50.0, 1.555277),
    (0.0, -3.0, None),  # 17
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
