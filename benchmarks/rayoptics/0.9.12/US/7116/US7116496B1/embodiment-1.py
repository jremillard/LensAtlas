"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.34, table 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 365.0  # nm
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 5.304  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 4.59626e-10, -8.87321e-15, 2.79771e-20, 7.00047e-23, -7.87543e-27),
    6: (0.0, -3.68142e-11, 1.06325e-15, -6.0262e-20, 2.04254e-24, -2.37962e-29),
    7: (0.0, -2.91291e-13, 1.45193e-19, -6.47718e-24, 4.88039e-29, 0.0),
    8: (0.0, -3.68142e-11, 1.06325e-15, -6.0262e-20, 2.04254e-24, -2.37962e-29),
    10: (0.0, 4.59626e-10, -8.87321e-15, 2.79771e-20, 7.00047e-23, -7.87543e-27),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 80.0, 1.627429),  # 1
    (0.0, 0.0, None),
    (0.0, 68.0, 1.474541),
    (-150.394, 1.0, None),
    (-150.417, 184.8479, 1.579311),  # 5
    (-324.61, 860.8484, None),
    (-1200.444, -860.8484, "mirror"),
    (-324.61, -184.8479, 1.579311),
    (-150.417, -1.0, None),
    (-150.394, -68.0, 1.474541),  # 10
    (0.0, 0.0, None),
    (0.0, -80.0, 1.627429),
    (0.0, -5.304, None),  # 13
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
