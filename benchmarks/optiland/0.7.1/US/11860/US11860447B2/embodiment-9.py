"""US11860447B2/embodiment-9: camera lens, 5 elements, 10.43 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 10.43 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -1.38, None),  # 1: stop
    (2.706, 2.248, (1.545, 56.1)),
    (-15.67, 0.197, None),
    (-38.348, 0.474, (1.686, 18.4)),
    (6.18, 1.2, None),  # 5
    (18.044, 0.335, (1.544, 56.1)),
    (3.212, 0.152, None),
    (INF, 1.448, None),
    (24.204, 0.464, (1.686, 18.4)),
    (-51.217, 1.0, None),  # 10
    (-3.444, 0.7, (1.685, 18.5)),
    (-3.678, 0.462, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.202, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (-0.32982, 3.2184e-04, 6.7936e-04, -6.1405e-04, 3.1606e-04, -9.8047e-05, 1.7617e-05, -1.7278e-06, 6.8828e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, 1.552e-03, -3.2084e-03, 2.233e-03, -7.6741e-04, 1.4249e-04, -1.3984e-05, 5.7138e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 8.4669e-03, -5.6377e-03, 3.2651e-03, -3.0453e-04, -3.5147e-04, 1.5656e-04, -2.6298e-05, 1.6485e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-9.832, 2.0445e-02, -2.8924e-03, 4.9591e-04, 2.38e-03, -1.8439e-03, 5.9863e-04, -7.485e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -6.549e-02, 1.7425e-02, -1.7279e-02, 1.7023e-02, -1.1942e-02, 4.177e-03, -6.0322e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (3.9195, -8.0424e-02, 2.4188e-03, 2.8651e-02, -6.8531e-02, 8.0842e-02, -5.6247e-02, 2.1027e-02, -3.3171e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -3.2199e-02, -5.1404e-02, 7.6578e-02, -9.0623e-02, 6.641e-02, -3.1225e-02, 9.1648e-03, -1.5077e-03, 1.0736e-04, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -1.2035e-02, -9.1195e-02, 1.5947e-01, -1.8945e-01, 1.4628e-01, -7.4772e-02, 2.521e-02, -5.3898e-03, 6.627e-04, -3.5686e-05, 0.0, 0.0, 0.0),
    11: (-1.0, 5.9172e-02, -1.4002e-01, 1.9e-01, -1.575e-01, 8.3698e-02, -2.9603e-02, 7.1058e-03, -1.1509e-03, 1.2082e-04, -7.4314e-06, 2.0314e-07, 0.0, 0.0),
    12: (0.0, 8.5802e-02, -2.2497e-01, 3.1712e-01, -2.9148e-01, 1.8832e-01, -8.849e-02, 3.0549e-02, -7.7146e-03, 1.403e-03, -1.7835e-04, 1.5006e-05, -7.4933e-07, 1.6787e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11860447B2/embodiment-9")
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
