"""USRE46711E/embodiment-6: miniature camera lens, 7 elements, 5.38 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.38 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.24, None),  # 1: stop
    (2.99997, 0.606, (1.544, 55.9)),
    (-67.6126, 0.072, None),
    (8.5679, 0.273, (1.634, 23.8)),
    (4.3617, 0.509, None),  # 5
    (-26.0551, 0.471, (1.544, 55.9)),
    (16.2199, 0.098, None),
    (4.8632, 0.586, (1.544, 55.9)),
    (-15.971, 0.637, None),
    (-1.60913, 0.33, (1.634, 23.8)),  # 10
    (-2.5201, 0.07, None),
    (-25.2863, 0.823, (1.535, 56.3)),
    (-1.65335, 0.051, None),
    (28.2038, 1.235, (1.535, 56.3)),
    (1.56475, 0.9, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.376, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.401544, -1.5644e-03, -2.89629e-03, 5.74626e-03, -9.82788e-03, 7.50285e-03, -2.25574e-03),
    3: (-50.0, -3.80636e-02, 4.41253e-02, -2.40812e-02, -1.13343e-03, 7.58909e-03, -3.29879e-03),
    4: (-8.42402, -8.19776e-02, 6.66015e-02, -3.05395e-02, 9.24213e-04, 5.01905e-03, -2.22159e-03),
    5: (-9.30597, -4.6855e-02, 2.79083e-02, -1.33958e-02, 3.07751e-03, -1.11147e-03, 2.12328e-04),
    6: (3.0, -1.2463e-02, -7.2004e-03, 6.99479e-04, -1.24872e-03, 0.0, 0.0),
    7: (-9.69905, -4.82613e-02, 3.37685e-03, -2.79449e-03, -9.37756e-05, 0.0, 0.0),
    8: (-20.0, -2.98065e-02, -1.29738e-02, 2.81599e-03, -6.7244e-04, -4.96332e-04, 1.90099e-04),
    9: (-3.24011, -6.80002e-03, -2.28135e-02, 3.46632e-03, 2.15464e-07, -1.38855e-04, 4.01335e-05),
    10: (-1.08216, 8.05669e-02, -8.91292e-02, 4.20982e-02, -1.47389e-02, 3.8192e-03, -4.44578e-04),
    11: (-2.91816, 2.11134e-02, -3.01124e-02, 1.24422e-02, -3.90392e-03, 8.23878e-04, -6.55653e-05),
    12: (5.0, -3.12302e-02, 1.4704e-02, -4.37468e-03, 3.12703e-04, 1.96691e-05, -9.39014e-07),
    13: (-3.91428, -2.53693e-02, 1.66451e-03, 4.26941e-03, -1.35527e-03, 1.57833e-04, -6.65177e-06),
    14: (-1.0, -4.42218e-02, 7.06313e-03, -2.47434e-04, -2.49118e-05, -5.34985e-07, 1.89711e-07),
    15: (-5.65225, -1.83434e-02, 2.88292e-03, -3.18087e-04, 2.05537e-05, -7.46457e-07, 1.10386e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("USRE46711E/embodiment-6")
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
