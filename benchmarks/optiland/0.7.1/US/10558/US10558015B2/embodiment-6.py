"""US10558015B2/embodiment-6: camera lens, 6 elements, 2.855 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.855 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (56.23844631, 6.273, (1.639, 44.87)),  # 1
    (8.221048079, 5.354, None),
    (-46.51362775, 1.739, (1.497, 81.61)),
    (5.322993263, 9.457, None),
    (57.21627912, 8.777, (1.639, 44.87)),  # 5
    (-11.28176743, -0.626, None),
    (INF, 0.676, None),  # 7: stop
    (6.882336686, 7.43, (1.497, 81.61)),
    (-8.474933928, 0.064, None),
    (-8.331350283, 0.551, (2.003, 19.32)),  # 10
    (24.72557979, 1.212, None),
    (6.443730017, 7.3, (1.565, 58)),
    (-13.51157637, 0.8, None),
    (INF, 0.5, (1.517, 64.13)),
    (INF, 0.495, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-4.575855, 1.264085e-03, -6.536424e-05, 2.537458e-06, -7.782257e-08),
    13: (-34.96281, 1.432606e-03, 8.152553e-06, -2.088992e-06, -2.009944e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10558015B2/embodiment-6")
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
