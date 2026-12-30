"""Lithography lens with two mirrors, 157 nm, NA 0.75, table 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.6  # nm
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 201.4588  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -9.61173e-09, -2.14569e-13, 7.5916e-18, -5.90665e-22, 0.0, 0.0),
    3: (0.0, -1.55615e-07, -4.68023e-12, 3.66473e-18, 2.76851e-21, 4.46701e-25, 0.0),
    6: (0.0, -1.49247e-07, 2.48237e-12, 1.10343e-15, -6.65598e-20, -2.15738e-24, 0.0),
    8: (0.0, -9.40388e-08, -4.01544e-12, -6.89483e-17, 1.70469e-20, -6.15241e-24, 0.0),
    10: (0.0, 1.88036e-08, -1.59516e-12, -3.15148e-16, -2.20945e-20, 0.0, 0.0),
    13: (0.0, 1.67077e-07, -2.42295e-12, 1.58927e-15, -1.11815e-19, 1.37831e-23, 0.0),
    15: (0.0, -1.42562e-07, 2.11e-11, -3.82147e-15, 2.44894e-19, 0.0, 0.0),
    16: (17.06579, 7.654e-09, -7.96595e-15, -8.9574e-19, 6.26276e-23, -1.26805e-27, 1.50073e-32),
    18: (17.06579, 7.654e-09, -7.96595e-15, -8.9574e-19, 6.26276e-23, -1.26805e-27, 1.50073e-32),
    20: (17.06579, 7.654e-09, -7.96595e-15, -8.9574e-19, 6.26276e-23, -1.26805e-27, 1.50073e-32),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (199.4802, 23.6189, 1.56),  # 1
    (1933.2675, 269.2901, None),
    (248.9463, 38.4449, 1.56),
    (1002.9474, 19.112, None),
    (109.3351, 28.6306, 1.56),  # 5
    (143.401, 21.0, None),
    (0.0, 35.4787, None),
    (-1979.6492, 27.8589, 1.56),
    (215.9777, 13.6424, None),
    (838.3987, 20.3225, 1.56),  # 10
    (-252.7298, 143.5573, None),
    (-475.0282, 25.5347, 1.56),
    (-98.4914, 12.588, None),
    (174.9476, 50.0, 1.56),
    (249.0939, 370.28, None),  # 15
    (-965.4467, 42.8265, 1.56),
    (-8820.5445, -42.8265, "mirror"),
    (-965.4467, -223.7172, None),
    (346.8643, 223.7172, "mirror"),
    (-965.4467, 42.8265, 1.56),  # 20
    (-8820.5445, 10.0, None),  # 21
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
