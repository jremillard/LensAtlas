"""US8717687B2/embodiment-6: miniature camera lens, 5 elements, 2.92 mm, f/1.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.92 / 1.79

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.17, None),  # 1: stop
    (1.71863, 0.542, (1.544, 55.9)),
    (226.5263, 0.191, None),
    (36.4093, 0.251, (1.64, 23.3)),
    (2.37776, 0.156, None),  # 5
    (2.81124, 0.528, (1.544, 55.9)),
    (77.6762, 0.288, None),
    (-3.7259, 0.538, (1.544, 55.9)),
    (-0.71352, 0.05, None),
    (-5.0392, 0.611, (1.544, 55.9)),  # 10
    (0.86726, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.241, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.541364, -3.7086e-02, 1.06995e-01, -4.67024e-01, 6.6984e-01, -4.01306e-01, -1.04086e-01, 8.36021e-04),
    3: (-1.0, -5.24711e-02, -1.55566e-01, 2.315e-01, -5.5421e-01, 6.99044e-01, -8.29564e-01, 4.67095e-01),
    4: (10.0, -2.4476e-01, 1.49342e-01, -4.39776e-01, 9.17764e-01, -1.43368e+00, 9.0547e-01, 4.48389e-03),
    5: (-9.34528, -1.68333e-01, 2.35061e-01, -3.12379e-01, 2.12406e-01, -5.37285e-02, -5.69246e-02, 4.09839e-02),
    6: (-51.6238, 1.16134e-01, -2.65785e-01, 2.01303e-01, -2.59356e-02, -7.84629e-02, -7.28589e-03, 2.0553e-02),
    7: (-20.0, -1.89176e-01, 4.68561e-01, -7.97355e-01, 5.1055e-01, -1.27709e-02, -1.98981e-01, 8.50954e-02),
    8: (2.88857, -3.16277e-01, 6.13392e-01, -5.33687e-01, 1.85654e-01, -4.92174e-02, -1.5027e-02, 1.05868e-02),
    9: (-3.29708, -2.34274e-01, 2.44879e-01, -2.95627e-02, -4.00122e-02, 7.28387e-03, 1.40404e-03, 0.0),
    10: (-1.0, 1.927e-02, -8.26176e-02, 4.67778e-02, -1.49216e-02, 3.15151e-03, -8.19066e-04, 1.20768e-03),
    11: (-6.13143, -8.48772e-02, 3.73628e-02, -1.32394e-02, 2.4399e-03, -2.68962e-04, 1.55768e-05, 2.73739e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8717687B2/embodiment-6")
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
