"""US9726857B2/embodiment-5: miniature camera lens, 6 elements, 5.96 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.96 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.511, None),  # 1: stop
    (1.936, 1.097, (1.544, 55.9)),
    (-7.093, 0.061, None),
    (-29.566, 0.25, (1.65, 21.5)),
    (7.051, 0.095, None),  # 5
    (2.897, 0.28, (1.65, 21.5)),
    (2.037, 0.545, None),
    (9.246, 0.28, (1.544, 55.9)),
    (2.345, 0.197, None),
    (-23.104, 0.34, (1.65, 21.5)),  # 10
    (-4.781, 1.067, None),
    (8.557, 0.527, (1.65, 21.5)),
    (3.819, 0.2, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.1, None),  # 15
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.252, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.37947, -1.2114e-02, 1.8e-02, -5.4637e-02, 7.2232e-02, -5.3347e-02, 2.0387e-02, -3.2846e-03),
    3: (24.82, -1.7976e-01, 5.2403e-01, -7.3021e-01, 6.2503e-01, -3.241e-01, 9.196e-02, -1.0748e-02),
    4: (-90.0, -2.9206e-01, 7.3508e-01, -1.0227e+00, 8.8822e-01, -4.7233e-01, 1.4021e-01, -1.7533e-02),
    5: (32.091, -1.426e-01, 2.6526e-01, -3.2086e-01, 2.2392e-01, -6.5683e-02, -3.5582e-03, 4.876e-03),
    6: (-1.3375, -5.7876e-03, -1.8637e-03, 2.0456e-02, 3.9322e-03, -2.0117e-03, -1.4591e-03, 1.4401e-03),
    7: (-1.1365, 4.7289e-03, 2.7692e-02, 2.6736e-02, 5.4937e-03, -6.739e-03, -1.2641e-03, 6.8597e-03),
    8: (55.005, -1.7243e-01, 2.4436e-01, -4.7993e-01, 7.8261e-01, -7.466e-01, 3.6256e-01, -6.9942e-02),
    9: (-28.299, 5.9883e-02, 3.03e-02, -2.4569e-01, 4.3032e-01, -3.5251e-01, 1.3637e-01, -2.0849e-02),
    10: (90.0, -8.5047e-02, 4.8796e-01, -8.8116e-01, 9.4917e-01, -5.8749e-01, 1.9215e-01, -2.6354e-02),
    11: (4.2798, -4.1521e-02, 2.4538e-01, -2.8695e-01, 2.0861e-01, -7.5748e-02, 9.6842e-03, 1.9078e-04),
    12: (-33.5, -1.7684e-01, 1.567e-01, -1.061e-01, 4.6932e-02, -1.2877e-02, 1.9744e-03, -1.2703e-04),
    13: (-51.032, -1.105e-01, 6.9226e-02, -3.421e-02, 1.0347e-02, -1.8292e-03, 1.6542e-04, -5.4109e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9726857B2/embodiment-5")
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
