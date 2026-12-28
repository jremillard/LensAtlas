"""US12498542B2/example-11: wide-angle lens, 11 elements, 10.79 mm, f/2.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 10.79 / 2.79

ROWS = [  # radius, thickness, (index, Abbe number)
    (110.2093, 2.665, (1.48749, 70.24)),  # 1
    (19.3776, 9.0322, None),
    (54.6458, 1.0014, (1.8208, 42.71)),
    (13.4917, 0.3924, None),
    (10.0432, 4.0033, (1.95906, 17.47)),  # 5
    (8.6657, 3.2775, None),
    (-66.5912, 1.4283, (1.62041, 60.29)),
    (45.435, 0.4608, None),
    (20.2283, 3.9912, (1.85478, 24.8)),
    (11.7984, 3.9289, (1.57135, 52.95)),  # 10
    (-11.8513, 1.0428, None),
    (INF, 0.4116, None),  # 12: stop
    (12.4913, 4.0986, (1.95906, 17.47)),
    (9.0381, 2.1174, (1.7725, 49.6)),
    (14.9077, 0.7881, None),  # 15
    (-71.4133, 2.0764, (1.88202, 37.22)),
    (-9.449, 1.2662, None),
    (-7.6282, 3.3609, (1.78472, 25.68)),
    (-25.5917, 3.2817, (1.603, 65.44)),
    (-11.0195, 11.8703, None),  # 20
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    3: (-4.5872804, -1.7723408e-04, 4.2601681e-04, 4.8830254e-04, -1.6440439e-04, 1.7427814e-05, -4.0732978e-07, -1.4854976e-08, -4.4968986e-09, 4.1663696e-10, -2.4214904e-11, 9.571205e-12, -1.3291327e-12, 7.3059047e-14, -1.4566536e-15),
    4: (0.2562021, -2.379572e-05, 1.2857153e-03, -4.7742259e-04, 3.9457371e-04, -1.4266173e-04, 2.3274116e-05, -1.5631983e-06, -2.4713984e-08, 1.3600302e-08, -2.3161044e-09, 3.4362093e-10, -3.0270355e-11, 1.2911591e-12, -1.9097262e-14),
    7: (1.9650445, 8.3405026e-05, -1.2261619e-04, -1.3643822e-04, 4.3140555e-05, -2.1603883e-06, -6.9387124e-07, -2.6776732e-08, 2.2969075e-08, -2.0470368e-09, 2.6293603e-09, -9.3974328e-10, 1.2992086e-10, -9.0403491e-12, 3.3374351e-13),
    8: (-3.5253901, -9.2880185e-05, 1.366123e-05, -3.4719119e-04, 1.6907183e-04, -2.8486213e-05, -2.9110811e-06, 1.6007481e-06, -5.720931e-08, -3.8303464e-08, 4.4035302e-09, -6.1278769e-11, 6.526949e-12, -5.9557429e-13, -1.0257983e-13),
    16: (5.5407719, -2.5373787e-04, 4.8601159e-04, -2.6853242e-04, 9.7531853e-05, -1.6554934e-05, -5.8231026e-07, 6.2777783e-07, 1.3018601e-08, -9.5421032e-09, -5.7418238e-09, 1.5014439e-09, -1.0827026e-10, 1.6600214e-11, -2.3545287e-12),
    17: (0.0317034, 1.4237308e-04, 8.6124655e-06, 1.9306414e-04, -1.1790007e-04, 3.9728412e-05, -5.8971785e-06, -1.2755554e-08, 1.0720243e-07, -1.0202076e-09, -8.5039384e-10, -3.7090651e-10, 7.5101849e-11, -6.5249344e-13, 2.8399339e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12498542B2/example-11")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
