"""US11460678B2/embodiment-11: wide-angle lens, 7 elements, 1.46 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.46 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.659, 0.839, (1.545, 56)),  # 1
    (2.029, 1.105, None),
    (5.802, 0.338, (1.614, 26)),
    (8.453, 0.376, None),
    (INF, -0.052, None),  # 5: stop
    (5.051, 0.42, (1.583, 30.2)),
    (-8.502, 0.035, None),
    (4.089, 0.812, (1.544, 55.9)),
    (-2.925, 0.234, None),
    (106.856, 0.25, (1.68, 15.4)),  # 10
    (3.453, 0.077, None),
    (2.212, 1.187, (1.544, 55.9)),
    (-3.089, 0.359, None),
    (11.025, 0.629, (1.705, 14)),
    (2.798, 0.3, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.295, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-51.925, 5.8896e-02, -2.2499e-02, 6.4423e-03, -1.3152e-03, 1.8748e-04, -1.8141e-05, 1.1341e-06, -4.124e-08, 6.6285e-10),
    2: (-0.97975, 2.5901e-01, -2.1636e-01, 3.1943e-01, -3.4825e-01, 2.1214e-01, -3.3184e-02, -3.7506e-02, 2.1261e-02, -3.3134e-03),
    3: (0.0, -5.4667e-02, -2.0663e-02, 2.8239e-02, 7.0456e-03, -5.9735e-02, 1.3137e-01, -1.3832e-01, 6.7596e-02, -1.2495e-02),
    4: (-53.609, 5.2127e-02, -4.6921e-02, 5.4993e-01, -2.0767e+00, 5.7052e+00, -1.0234e+01, 1.1845e+01, -8.0983e+00, 2.4307e+00),
    6: (0.0, 6.73e-02, 2.0314e-01, -7.6969e-01, -2.3692e+00, 4.4514e+01, -2.1518e+02, 5.1359e+02, -6.2065e+02, 3.0343e+02),
    7: (0.0, 1.0042e-01, -2.1881e-01, 6.7058e-01, -4.9528e-01, -2.6688e+00, 1.0869e+01, -1.8518e+01, 1.5457e+01, -5.1442e+00),
    8: (0.0, 8.8713e-02, -2.5889e-01, 6.8351e-01, -1.1316e+00, 9.5417e-01, 9.2045e-02, -9.6554e-01, 7.8609e-01, -2.1259e-01),
    9: (-20.813, -1.7197e-01, -4.0333e-01, 2.0187e+00, -5.9254e+00, 1.1157e+01, -1.3326e+01, 9.8136e+00, -4.0555e+00, 7.1894e-01),
    10: (-90.0, -9.5498e-02, -7.8508e-01, 2.581e+00, -6.5056e+00, 1.0998e+01, -1.2711e+01, 9.742e+00, -4.311e+00, 8.1139e-01),
    11: (-1.0, -1.9516e-01, -4.2248e-01, 1.8298e+00, -3.4708e+00, 3.9425e+00, -2.8185e+00, 1.2432e+00, -3.0695e-01, 3.2124e-02),
    12: (-11.106, -1.6039e-01, -1.0552e-01, 5.7365e-01, -7.0281e-01, 3.6674e-01, -1.9724e-02, -7.1382e-02, 3.2177e-02, -4.4982e-03),
    13: (0.0, -5.0779e-02, -1.0798e-01, 8.115e-02, 3.3697e-02, -5.1416e-02, 1.3135e-02, 4.0087e-03, -2.5819e-03, 3.6751e-04),
    14: (0.0, -1.4576e-01, 7.1288e-02, -5.8122e-01, 1.0387e+00, -8.7177e-01, 4.1192e-01, -1.134e-01, 1.7056e-02, -1.0842e-03),
    15: (0.0, -2.8146e-02, -1.3565e-01, 1.2211e-01, -5.362e-02, 1.4014e-02, -2.2919e-03, 2.3089e-04, -1.3139e-05, 3.2349e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11460678B2/embodiment-11")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
