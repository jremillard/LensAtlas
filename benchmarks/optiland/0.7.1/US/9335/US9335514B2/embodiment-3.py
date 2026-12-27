"""US9335514B2/embodiment-3: miniature camera lens, 5 elements, 1.29 mm, f/1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.29 / 1.63

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.267, 0.476, (1.639, 23.5)),  # 1
    (7.865, 0.309, None),
    (INF, 0.011, None),  # 3: stop
    (-74.193, 0.431, (1.544, 55.9)),
    (-1.375, 0.015, None),  # 5
    (-100.0, 0.23, (1.639, 23.5)),
    (2.271, 0.054, None),
    (-3.229, 0.591, (1.544, 55.9)),
    (-0.503, 0.03, None),
    (0.736, 0.28, (1.544, 55.9)),  # 10
    (0.383, 0.375, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.19, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-29.497, 2.7889e-01, -4.5636e-02, -1.257e-01, 6.0131e-01, -7.2469e-01, 3.8853e-01, 0.0),
    2: (-51.09, 7.0176e-01, -6.8116e-02, 1.1847e-01, -1.0006e+01, 6.7986e+01, -9.6252e+01, 0.0),
    4: (-57.05, 6.5859e-02, 1.0224e+00, -4.3953e+01, 3.1146e+02, -9.8573e+02, 0.0, 0.0),
    5: (-1.2389, -4.8622e+00, 4.6295e+01, -2.9477e+02, 9.1008e+02, -1.0769e+03, 0.0, 0.0),
    6: (21.746, -5.6559e+00, 4.1843e+01, -2.6417e+02, 8.257e+02, -9.1892e+02, 0.0, 0.0),
    7: (4.5498, -4.3452e-01, -3.092e+00, 6.7341e+00, -4.8757e+00, 0.0, 0.0, 0.0),
    8: (8.228, 1.8842e+00, -8.2392e+00, 8.9443e+00, 4.8796e+01, -1.8327e+02, 2.4925e+02, -1.2763e+02),
    9: (-4.7513, -2.3406e+00, 1.1805e+01, -4.2959e+01, 9.4217e+01, -9.8474e+01, 3.8351e+01, 0.0),
    10: (-5.2763, -5.7672e-01, 6.7776e-01, -2.3428e+00, 6.296e+00, -9.0838e+00, 6.7223e+00, -1.9771e+00),
    11: (-3.2262, -6.3131e-01, 1.1946e+00, -2.3205e+00, 3.2877e+00, -2.8978e+00, 1.3808e+00, -2.6959e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9335514B2/embodiment-3")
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
