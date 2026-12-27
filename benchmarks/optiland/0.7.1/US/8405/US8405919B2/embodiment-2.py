"""US8405919B2/embodiment-2: miniature camera lens, 4 elements, 2.97 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.97 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.116, None),  # 1: stop
    (1.24283, 0.339, (1.544, 55.9)),
    (3.0731, 0.404, None),
    (4.2626, 0.234, (1.544, 55.9)),
    (2.40556, 0.394, None),  # 5
    (-2.56755, 0.574, (1.53, 55.8)),
    (-0.5223, 0.04, None),
    (1.8997, 0.241, (1.53, 55.8)),
    (0.44928, 0.7, None),
    (INF, 0.3, (1.516, 64.1)),  # 10
    (INF, 0.441, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.464729, 2.4682e-02, -3.35304e-02, 1.57375e-01, -4.52684e-01, -8.64164e-02, 0.0),
    3: (-1.0, -5.11805e-02, -1.23657e-01, 3.70396e-02, -2.30579e-01, -7.48167e-01, 0.0),
    4: (-1.0, -4.18851e-01, -1.0669e-01, -2.38094e-01, -3.20555e-01, 6.41982e-01, 1.51967e-01),
    5: (-1.0, -2.47124e-01, -7.20515e-02, 5.74152e-02, -3.36773e-02, -1.2159e-01, 5.28413e-01),
    6: (-8.7539, 1.28767e-01, -9.46741e-02, 1.19782e-01, -2.12502e-01, 9.27289e-02, 0.0),
    7: (-4.76257, -1.6492e-01, 1.57713e-01, 7.06963e-02, -8.2683e-02, 1.16225e-02, 0.0),
    8: (-5.2193, -2.67574e-01, 1.10601e-01, -1.70623e-02, -1.17143e-03, 1.50185e-03, -3.83819e-04),
    9: (-5.22747, -1.72407e-01, 7.3646e-02, -2.64292e-02, 4.80165e-03, -3.15488e-04, -2.53003e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8405919B2/embodiment-2")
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
