"""US8982483B2/embodiment-4: miniature camera lens, 4 elements, 4.34 mm, f/2.69. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.34 / 2.69

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.19, None),  # 1: stop
    (1.61236, 0.625, (1.544, 55.9)),
    (13.4771, 0.357, None),
    (-1.83372, 0.451, (1.633, 23.4)),
    (-3.6792, 0.617, None),  # 5
    (5.848, 0.85, (1.544, 55.9)),
    (-2.57002, 0.732, None),
    (-0.53146, 0.368, (1.53, 55.8)),
    (-0.83591, 0.4, None),
    (INF, 0.2, (1.516, 64.1)),  # 10
    (INF, 0.555, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.6967, 2.16327e-02, -3.48686e-02, 8.4545e-02, -1.18608e-01, 1.5952e-03),
    3: (6.63067, -5.56811e-02, -1.07224e-01, 2.89332e-02, -4.95659e-02, -1.41754e-03),
    4: (2.09961, -3.3928e-02, 3.08997e-02, 4.20019e-02, 6.62167e-02, -5.19517e-04),
    5: (6.27084, -3.59175e-03, 4.9875e-02, 2.97319e-02, 3.47707e-02, -7.48993e-03),
    6: (4.13705, -6.39515e-02, 1.23186e-04, -8.21483e-03, -1.46453e-03, 6.3155e-04),
    7: (-2.62461, -4.62482e-02, -2.54651e-02, 2.19546e-02, -6.86056e-03, 8.12357e-04),
    8: (-1.62426, 1.3525e-02, 1.20152e-02, 3.86916e-03, -2.17725e-03, 2.47604e-04),
    9: (-2.32671, 9.5314e-02, -2.04111e-02, -1.00582e-04, 3.47033e-04, -1.30068e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8982483B2/embodiment-4")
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
