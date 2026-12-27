"""US9417434B1/embodiment-5: miniature camera lens, 6 elements, 4.69 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.69 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.521, 0.587, (1.535, 55.7)),  # 1
    (5.473, 0.032, None),
    (6.195, 0.23, (1.64, 23.3)),
    (2.991, 0.105, None),
    (INF, 0.039, None),  # 5: stop
    (2.039, 0.795, (1.544, 55.9)),
    (8.8, 0.367, None),
    (-1.879, 0.799, (1.64, 23.3)),
    (-3.723, 0.445, None),
    (-2.217, 0.23, (1.535, 55.7)),  # 10
    (45.872, 0.05, None),
    (-43.29, 0.691, (1.64, 23.3)),
    (-5.825, 0.2, None),
    (INF, 0.24, (1.517, 64.2)),
    (INF, 0.132, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.3003, -2.5446e-02, -2.9499e-02, 3.7232e-02, -7.8839e-02, 7.0235e-02, -2.5091e-02),
    2: (-1.0, -1.2561e-01, 1.5512e-01, -5.4824e-02, -1.3807e-01, 2.1461e-01, -8.5981e-02),
    3: (22.771, -1.9626e-01, 3.0768e-01, -2.6844e-01, 2.0226e-02, 1.6763e-01, -7.7997e-02),
    4: (-29.2, -8.6845e-02, 1.8907e-01, -1.8925e-01, 1.6763e-01, -5.226e-02, 9.1113e-02),
    6: (-1.0, -1.35e-01, 1.9922e-01, -8.8442e-02, 3.3669e-02, 2.4023e-01, -1.383e-01),
    7: (-27.887, -9.1241e-02, -1.066e-01, 4.5814e-02, -6.0048e-02, -7.3616e-02, 2.2832e-01),
    8: (-1.0, -2.0584e-01, -3.4022e-01, 2.6534e-01, -1.1288e+00, 7.6579e-01, 1.2798e-01),
    9: (1.9261, 6.1546e-02, -1.3483e-01, 1.1067e-01, -4.3896e-02, -1.3494e-02, 1.6888e-02),
    10: (-6.0186, -2.1709e-01, -5.572e-02, 6.4902e-02, 2.2069e-02, -8.9877e-02, 4.8084e-02),
    11: (-50.0, -2.5969e-01, 9.2062e-02, 2.4941e-03, -2.5139e-02, 1.6174e-02, -3.3216e-03),
    12: (6.4452, 4.1015e-02, -1.1685e-02, 2.3468e-03, -3.1345e-04, 5.7533e-05, -1.0724e-05),
    13: (-90.0, 5.8884e-02, -2.1723e-02, 2.0073e-03, 6.8454e-04, -1.5921e-04, 4.485e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9417434B1/embodiment-5")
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
