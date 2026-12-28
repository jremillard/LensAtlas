"""US8593737B2/embodiment-1: miniature camera lens, 5 elements, 6.03 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.03 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.61758, 0.724, (1.64, 23.3)),  # 1
    (1.99308, 0.422, None),
    (INF, 0.275, None),  # 3: stop
    (14.759, 1.053, (1.544, 55.9)),
    (-2.98184, 1.243, None),  # 5
    (-2.91978, 0.944, (1.544, 55.9)),
    (-2.12483, 0.424, None),
    (-0.83961, 0.834, (1.64, 23.3)),
    (-1.83484, 0.05, None),
    (2.41186, 1.928, (1.544, 55.9)),  # 10
    (100.0, 1.5, None),
    (INF, 0.3, (1.516, 64.1)),
    (INF, 1.605, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.161285, -2.61088e-03, -1.83808e-03, 9.32589e-04, -1.04847e-04, 0.0, 0.0),
    2: (1.66424, -1.9408e-02, -2.63893e-02, 2.20631e-02, -1.44201e-02, 0.0, 0.0),
    4: (1.0, -1.21692e-02, -6.68325e-03, 6.07931e-03, 2.05031e-03, -5.56801e-04, 0.0),
    5: (0.530031, -1.70007e-02, -3.4682e-03, 1.40178e-03, 7.26463e-04, -1.03741e-03, 4.82007e-04),
    6: (1.0, -1.1812e-02, 5.78436e-04, 1.46097e-04, 3.01165e-04, 0.0, 0.0),
    7: (-0.12968, -6.51458e-03, -1.11677e-03, 3.46096e-04, 3.58696e-05, 0.0, 0.0),
    8: (-1.94038, -4.17311e-02, 1.0277e-02, -8.0314e-04, 0.0, 0.0, 0.0),
    9: (-1.03124, 1.29493e-02, -1.09269e-03, 2.04488e-04, 5.883e-06, -4.18823e-06, 2.90076e-07),
    10: (-7.99668, -1.44825e-03, 2.84688e-04, -1.70285e-04, 1.93972e-05, -9.73145e-07, 0.0),
    11: (1.0, -2.4241e-04, -2.9797e-04, -4.50988e-05, 5.78107e-06, -2.45328e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8593737B2/embodiment-1")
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
