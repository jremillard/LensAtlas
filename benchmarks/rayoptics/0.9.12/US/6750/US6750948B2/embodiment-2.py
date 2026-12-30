"""Lithography system of mirrors, 13.4 nm, NA 0.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 746.6105  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.00941e-10, -3.38154e-16, -7.9315e-20, 2.23178e-23, -2.13046e-27, 0.0),
    2: (0.0, -2.11134e-09, 1.8371e-14, -2.43647e-18, 1.65197e-22, -8.27104e-27, 0.0),
    3: (0.0, -4.06226e-10, -1.69785e-15, 1.94147e-20, -1.12776e-25, 2.62277e-31, 0.0),
    4: (0.0, -1.97872e-10, -6.72995e-16, -1.23672e-21, 4.10935e-27, -3.86642e-32, 0.0),
    5: (0.0, -1.19524e-08, 3.97155e-13, 4.27744e-17, -2.22397e-20, 5.37147e-25, 0.0),
    6: (0.0, 3.37816e-11, 1.1785e-16, 1.24652e-21, -6.08219e-27, 2.39759e-31, -4.01656e-37),
    7: (0.0, 2.63882e-09, 1.33848e-14, 1.1081e-19, 9.23515e-25, 1.67508e-29, 1.05644e-34),
    8: (0.0, 6.24436e-11, 1.99597e-16, 5.07446e-22, 1.55185e-27, 5.76561e-34, 2.38959e-38),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-723.0529, -440.5503, "mirror"),  # 1
    (-1745.5483, 762.3215, "mirror"),
    (-3209.6344, -402.0086, "mirror"),
    (1082.6683, 580.5244, "mirror"),
    (201.6806, -353.518, "mirror"),  # 5
    (502.6918, 1138.3409, "mirror"),
    (1895.6942, -501.0113, "mirror"),
    (644.826, 513.0113, "mirror"),  # 8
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
