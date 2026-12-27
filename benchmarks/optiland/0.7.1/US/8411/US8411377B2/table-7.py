"""US8411377B2/table-7: miniature camera lens, 4 elements, 3.88 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.88 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.069, None),  # 1: stop
    (2.07727, 0.536, (1.53, 55.8)),
    (3.1215, 0.07, None),
    (1.83985, 0.306, (1.583, 30.2)),
    (1.99005, 0.744, None),  # 5
    (-3.3643, 0.884, (1.53, 55.8)),
    (-1.21628, 0.07, None),
    (1.50272, 0.442, (1.632, 23.4)),
    (0.88496, 1.0, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.761, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.763901, -7.86249e-03, 5.17383e-02, 3.96034e-02, -5.63269e-01, 7.02222e-01, 3.32559e-01, -7.53066e-01),
    3: (-1.0, -5.752e-01, 5.5376e-01, -1.62143e-01, -3.81951e-01, 3.36404e-01, 2.83737e-02, 1.59856e-02),
    4: (-1.0, -6.67041e-01, 1.45e-01, 6.02319e-01, -2.37638e-01, -5.43744e-01, -1.5114e-02, 5.55549e-01),
    5: (-1.0, -2.01777e-01, -9.6732e-02, 4.23752e-01, -2.12923e-01, 4.80684e-02, -2.80765e-01, 2.22999e-01),
    6: (-94.5002, -1.3428e-01, 2.30272e-01, -3.70974e-01, 2.29468e-01, -5.2518e-02, -5.29847e-03, 5.52092e-03),
    7: (-0.745129, 5.08555e-02, 3.52858e-02, -1.42033e-01, 9.33514e-02, -2.20398e-03, -2.64568e-02, 9.17299e-03),
    8: (-9.81161, -9.76516e-02, -2.4724e-02, 6.79471e-03, 1.02316e-03, -2.41116e-04, 9.92566e-05, -9.87739e-06),
    9: (-4.16425, -1.18992e-01, 3.17387e-02, -7.69309e-03, 1.09203e-03, 1.60595e-05, -3.48461e-05, 4.83239e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8411377B2/table-7")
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
