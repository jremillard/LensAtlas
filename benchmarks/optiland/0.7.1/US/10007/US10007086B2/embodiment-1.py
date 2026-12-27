"""US10007086B2/embodiment-1: camera lens, 8 elements, 3.67 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.67 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.669, 0.8, (1.729, 54.7)),  # 1
    (2.413, 1.602, None),
    (-65.926, 0.6, (1.603, 38)),
    (7.278, 0.1, None),
    (10.091, 2.793, (2.144, 17.8)),  # 5
    (30.373, 0.1, None),
    (INF, 0.1, None),  # 7: stop
    (6.68, 2.795, (1.786, 44.2)),
    (-3.92, 0.103, None),
    (-8.765, 0.6, (1.844, 24.8)),  # 10
    (5.247, 0.162, None),
    (7.165, 2.941, (1.729, 54.7)),
    (-8.809, 0.1, None),
    (7.308, 1.273, (1.729, 54.7)),
    (11.029, 0.1, None),  # 15
    (5.445, 0.8, (1.729, 54.7)),
    (5.39, 1.5, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 2.034, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.81166, 1.5899e-04, -6.9243e-05, 3.4945e-05, -5.2221e-06, 0.0),
    6: (55.467, 1.0212e-03, 5.3267e-04, -1.4216e-04, 2.2537e-05, 3.2813e-06),
    10: (1.4925, -1.1629e-03, -2.8426e-04, -1.133e-05, 5.5461e-06, -1.2435e-06),
    11: (0.84227, -3.5904e-04, -2.1883e-04, -3.2271e-07, 1.4112e-06, -1.5844e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10007086B2/embodiment-1")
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
