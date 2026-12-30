"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.16, table 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 404.7  # nm
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 8.0019  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 4.11217e-11, -1.91174e-15, 1.2928e-19, -2.62051e-24),
    10: (0.0, 4.11217e-11, -1.91174e-15, 1.2928e-19, -2.62051e-24),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 80.0, 1.619842),  # 1
    (0.0, 0.0, None),
    (0.0, 95.75, 1.469613),
    (-148.918, 0.0, None),
    (-148.918, 51.5, 1.606691),  # 5
    (-171.126, 0.0, None),
    (-171.126, 103.05, 1.550548),
    (-325.999, 861.761, None),
    (-1200.792, -861.761, "mirror"),
    (-325.999, -103.05, 1.550548),  # 10
    (-171.126, 0.0, None),
    (-171.126, -51.5, 1.606691),
    (-148.918, 0.0, None),
    (-148.918, -95.75, 1.469613),
    (0.0, 0.0, None),  # 15
    (0.0, -80.0, 1.619842),
    (0.0, -8.0019, None),  # 17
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
