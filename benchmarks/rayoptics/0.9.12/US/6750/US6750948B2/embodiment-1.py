"""Lithography system of mirrors, 13.4 nm, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 229.7827  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -3.77519e-09, 4.73841e-13, -1.29002e-16, 2.36639e-20, -2.61697e-24, 1.61937e-28, -4.29843e-33),
    2: (0.0, 1.61875e-09, 5.62543e-13, -4.90434e-17, 5.45619e-20, -2.48455e-23, 5.68776e-27, -5.27294e-31),
    3: (0.0, -5.74815e-08, 6.88376e-12, 2.0096e-15, -2.96733e-17, 1.11935e-19, -2.18345e-22, 1.82877e-25),
    4: (0.0, -4.61168e-10, -2.64132e-15, -2.21826e-20, 2.49734e-25, -2.31176e-29, 8.13793e-34, -1.29461e-38),
    5: (0.0, 2.15021e-09, 9.30299e-15, 6.80563e-20, 1.03608e-24, -5.84e-29, 3.81817e-33, -9.15374e-38),
    6: (0.0, 4.67711e-11, 8.24334e-17, 1.57264e-22, -2.45315e-29, 6.27355e-33, -6.45388e-38, 3.10016e-43),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-490.6822, -81.8895, "mirror"),  # 1
    (-952.9808, 101.1397, "mirror"),
    (232.5288, -212.2304, "mirror"),
    (370.8704, 1218.4117, "mirror"),
    (1853.2366, -616.013, "mirror"),  # 5
    (778.9512, 626.013, "mirror"),  # 6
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
out["magnification"] = magnification(lens)
print(json.dumps(out))
