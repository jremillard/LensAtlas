"""US11971523B2/example-1: miniature camera lens, 8 elements, 4.33 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.33 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2506, None),  # 1: stop
    (2.2436, 0.4177, (1.54, 55.9)),
    (6.6125, 0.3903, None),
    (8.8521, 0.2, (1.7, 30.3)),
    (2.514, 0.0826, None),  # 5
    (4.1843, 0.7271, (1.62, 60.3)),
    (-1.8875, 0.1473, None),
    (-4.1733, 0.2001, (1.61, 61.2)),
    (12.6519, 0.2651, None),
    (-204.783, 0.2084, (1.7, 30.3)),  # 10
    (10.0015, 0.1074, None),
    (3.638, 0.4292, (1.75, 44.9)),
    (9.9685, 0.4702, None),
    (18.5211, 0.2397, (1.54, 55.9)),
    (-213.338, 0.428, None),  # 15
    (-2.6898, 0.9234, (1.72, 29.6)),
    (10.3455, 0.1136, None),
    (INF, 0.2, (1.52, 64.2)),
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0745, -4.96e-03, 2.1437e-02, -9.117e-02, 2.0832e-01, -2.6042e-01, 1.5664e-01, -1.17e-02, -3.19e-02, 1.0755e-02),
    3: (0.3104, -4.86e-03, -6.384e-02, 3.3362e-01, -1.0365e+00, 1.9685e+00, -2.3306e+00, 1.6749e+00, -6.6924e-01, 1.1372e-01),
    4: (3.7825, -1.576e-01, 9.278e-02, -3.0708e-01, 9.0286e-01, -1.7928e+00, 2.2317e+00, -1.6795e+00, 6.9622e-01, -1.2183e-01),
    5: (-0.0311, -1.3614e-01, 1.0662e-01, -2.5104e-01, 6.1429e-01, -1.066e+00, 1.1772e+00, -7.8097e-01, 2.8304e-01, -4.304e-02),
    6: (-0.244, -3.062e-02, 3.6846e-02, -1.8099e-01, 4.7987e-01, -8.0074e-01, 8.348e-01, -5.1878e-01, 1.7537e-01, -2.486e-02),
    7: (-0.03, -4.16e-03, 6.0993e-02, -1.6577e-01, 2.5584e-01, -2.4279e-01, 1.3968e-01, -4.432e-02, 6.218e-03, -1.6e-04),
    8: (0.1753, 2.0573e-02, 2.2371e-01, -6.6965e-01, 1.156e+00, -1.274e+00, 9.1174e-01, -4.1029e-01, 1.0515e-01, -1.166e-02),
    9: (3.9537, -2.554e-02, 1.927e-01, -5.2534e-01, 8.0554e-01, -7.8562e-01, 4.9656e-01, -1.9585e-01, 4.3469e-02, -4.11e-03),
    10: (80.0, -4.477e-02, 7.522e-03, 8.7639e-02, -3.1189e-01, 4.8735e-01, -4.249e-01, 2.1557e-01, -5.96e-02, 6.934e-03),
    11: (21.9315, -7.201e-02, -4.069e-02, 2.0693e-01, -3.9287e-01, 4.511e-01, -3.1758e-01, 1.3424e-01, -3.139e-02, 3.13e-03),
    12: (-0.317, -7.966e-02, -1.541e-02, 6.1146e-02, -8.737e-02, 7.7896e-02, -4.247e-02, 1.3423e-02, -2.23e-03, 1.52e-04),
    13: (-1.636, -6.559e-02, 1.3905e-02, -2.432e-02, 3.0914e-02, -2.601e-02, 1.4738e-02, -5.35e-03, 1.106e-03, -9.7e-05),
    14: (-80.0, -1.1504e-01, -2.061e-02, 5.915e-03, 2.1906e-02, -3.179e-02, 2.205e-02, -8.4e-03, 1.637e-03, -1.2e-04),
    15: (-80.0, -2.069e-02, -4.995e-02, 5.3802e-02, -2.447e-02, -9.6e-04, 5.927e-03, -2.61e-03, 4.94e-04, -3.6e-05),
    16: (0.3378, 3.1357e-02, -2.561e-02, 1.8198e-02, 5.34e-04, -1.146e-02, 7.909e-03, -2.48e-03, 3.84e-04, -2.3e-05),
    17: (-2.8639, 8.34e-04, -1.68e-02, 1.0575e-02, -3.8e-03, 8.49e-04, -1.2e-04, 1.1e-05, -5.8e-07, 1.31e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11971523B2/example-1")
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
