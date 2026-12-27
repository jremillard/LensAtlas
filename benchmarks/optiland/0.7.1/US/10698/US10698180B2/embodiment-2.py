"""US10698180B2/embodiment-2: wide-angle lens, 7 elements, 1.23 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.23 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.753, 1.66, (1.569, 56.1)),  # 1
    (4.383, 2.799, None),
    (28.497, 1.07, (1.544, 55.9)),
    (1.361, 1.837, None),
    (11.344, 3.144, (1.639, 23.5)),  # 5
    (-5.801, 0.176, None),
    (INF, -0.126, None),  # 7: stop
    (-14.836, 1.476, (1.582, 30.2)),
    (-2.0, 0.311, None),
    (-72.857, 1.015, (1.639, 23.5)),  # 10
    (0.886, 0.03, (1.485, 53.2)),
    (0.885, 3.25, (1.544, 55.9)),
    (-2.528, 0.8, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.2, None),  # 15
    (INF, 0.4, (1.517, 64.2)),
    (INF, 0.663, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (14.957, -3.8869e-04, -3.4566e-05, 3.3615e-06, -2.5003e-08),
    4: (-2.9502, 8.6586e-02, -2.4275e-02, 6.3212e-03, -7.3426e-04),
    5: (-90.0, 1.9723e-04, -2.4922e-03, 7.1846e-04, -3.9509e-04),
    6: (-90.0, 1.5796e-01, -7.5142e-02, 1.0642e-02, 0.0),
    8: (-29.235, 2.3978e-01, -1.331e-01, 4.4597e-02, -7.0651e-03),
    9: (-3.7583, 2.1456e-02, -1.2005e-02, 1.338e-02, -3.4111e-03),
    10: (90.0, 3.1067e-02, -1.4102e-02, 5.6563e-03, -1.8197e-03),
    11: (-1.0682, -1.4917e-01, 1.0175e-01, -3.2856e-02, 3.4142e-03),
    12: (-1.3172, -1.3131e-01, 1.2528e-01, -4.4072e-02, 4.8467e-03),
    13: (-8.5029, -3.4036e-02, 1.3048e-02, -3.0881e-03, 2.9659e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 7: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10698180B2/embodiment-2")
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
