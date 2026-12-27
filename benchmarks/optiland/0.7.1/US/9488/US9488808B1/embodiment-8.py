"""US9488808B1/embodiment-8: miniature camera lens, 6 elements, 6.83 mm, f/2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.83 / 2.82

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.677, 0.887, (1.544, 55.9)),  # 1
    (-17.543, -0.087, None),
    (INF, 0.137, None),  # 3: stop
    (-47.245, 0.3, (1.639, 23.5)),
    (3.114, 0.335, None),  # 5
    (7.035, 0.402, (1.639, 23.5)),
    (10.501, 0.169, None),
    (-45.017, 0.34, (1.544, 55.9)),
    (4.558, 0.371, None),
    (7.345, 0.4, (1.639, 23.5)),  # 10
    (21.428, 1.521, None),
    (-2.704, 0.499, (1.544, 55.9)),
    (-6.797, -0.2, None),
    (INF, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),  # 15
    (INF, 0.413, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-5.6248, 1.445e-01, -9.0903e-02, 6.3899e-02, -3.3089e-02, 5.2355e-03, -1.0086e-03, 0.0),
    2: (10.013, -1.1902e-01, 3.4401e-01, -5.1746e-01, 4.0165e-01, -1.6314e-01, 2.6794e-02, 0.0),
    4: (69.603, -1.5478e-01, 5.3452e-01, -7.5153e-01, 6.175e-01, -2.656e-01, 4.7083e-02, 0.0),
    5: (7.1917, -1.3207e-01, 3.657e-01, -3.7892e-01, 2.3795e-01, 1.0689e-01, -1.3551e-01, 0.0),
    6: (-24.36, -1.3235e-01, 1.9876e-01, -2.0307e-02, 1.4762e-02, 7.6958e-04, -2.153e-02, 0.0),
    7: (89.69, -1.8991e-01, 3.2715e-01, -1.5146e-01, -6.1641e-02, 2.3724e-01, -1.3563e-01, 0.0),
    8: (15.391, -1.9072e-01, 4.815e-01, -5.5515e-01, 2.8092e-01, 3.7067e-02, -4.9472e-02, 0.0),
    9: (-8.3513, -1.1131e-01, 4.1094e-01, -5.5591e-01, 4.0306e-01, -1.5261e-01, 2.54e-02, 0.0),
    10: (14.261, -1.3824e-01, 1.6932e-01, -9.5185e-02, 2.6501e-02, -2.7971e-03, -2.9446e-04, 0.0),
    11: (90.0, -8.6454e-02, 9.1772e-02, -5.6137e-02, 3.3502e-02, -1.5087e-02, 3.5445e-03, -3.349e-04),
    12: (0.16777, -1.0442e-01, 1.0696e-01, -6.1209e-02, 1.9175e-02, -2.9573e-03, 1.9328e-04, -2.3601e-06),
    13: (-19.065, -1.2712e-01, 9.0677e-02, -4.0454e-02, 9.7446e-03, -1.196e-03, 4.7399e-05, 2.2272e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9488808B1/embodiment-8")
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
