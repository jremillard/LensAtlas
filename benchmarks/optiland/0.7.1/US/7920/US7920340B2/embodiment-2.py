"""US7920340B2/embodiment-2: miniature camera lens, 4 elements, 6.59 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.59 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.319, None),  # 1: stop
    (1.80904, 0.934, (1.544, 55.9)),
    (-8.7148, 0.07, None),
    (-6.5381, 0.399, (1.608, 25.6)),
    (5.3197, 1.036, None),  # 5
    (-1.95744, 1.674, (1.53, 55.8)),
    (-1.88643, 0.543, None),
    (14.402, 0.73, (1.53, 55.8)),
    (3.1634, 0.78, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.786, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.185763, 2.62029e-03, -2.74456e-03, 6.80837e-03, -7.98348e-03, 0.0, 0.0, 0.0),
    3: (-358.739, -2.31797e-02, -1.07309e-02, 2.94374e-03, -1.74203e-03, 0.0, 0.0, 0.0),
    4: (-170.795, 6.60629e-03, -1.43853e-02, 1.49659e-02, 7.3343e-04, 0.0, 0.0, 0.0),
    5: (14.7608, 4.95303e-02, 3.30239e-03, -1.16095e-02, 2.6041e-02, 0.0, 0.0, 0.0),
    6: (-1.36276, -5.4792e-02, -1.58679e-02, -5.50328e-03, 3.54674e-03, -9.18584e-04, -2.24921e-04, 6.81756e-05),
    7: (-0.704278, 9.77416e-03, -2.87642e-03, 6.47202e-04, 5.31299e-05, 1.76272e-05, -2.63327e-07, -1.18913e-06),
    8: (-360.327, -2.15929e-02, 3.81409e-03, -1.36033e-04, -1.34563e-05, 3.2232e-07, 1.41414e-07, -1.14144e-08),
    9: (-12.622, -2.09798e-02, 2.48696e-03, -2.46666e-04, 1.28619e-05, 4.59302e-07, -4.2448e-08, -2.20005e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US7920340B2/embodiment-2")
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
