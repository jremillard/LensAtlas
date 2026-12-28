"""US8432622B2/embodiment-1: wide-angle lens, 4 elements, 1.55 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.55 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.0762, 0.759, (1.514, 56.8)),  # 1
    (2.10392, 5.963, None),
    (INF, 0.15, None),  # 3: stop
    (-10.0, 1.964, (1.543, 56.5)),
    (-0.93212, 0.356, None),  # 5
    (-2.36863, 0.5, (1.65, 21.4)),
    (2.0, 0.25, None),
    (4.3224, 1.8, (1.543, 56.5)),
    (-1.74118, 1.3, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.742, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.352591, -2.25021e-04, -8.54015e-05, 3.45667e-06, -5.60312e-08, 0.0),
    2: (-0.674486, 5.19502e-03, -9.91951e-04, 9.05206e-05, -8.42389e-06, 0.0),
    4: (3.0, -1.1071e-01, 2.27026e-01, -5.1827e-01, 3.58628e-01, 0.0),
    5: (-2.7683, -8.17732e-02, 3.11266e-02, -1.8095e-02, 4.3271e-03, 0.0),
    6: (-20.0, -2.96268e-02, 3.42145e-03, 4.23359e-03, -7.45529e-04, 0.0),
    7: (-9.15329, -9.87215e-03, 2.22056e-03, -5.69019e-04, 4.17867e-05, 0.0),
    8: (-2.17998, -1.88236e-03, 1.63832e-04, 1.04585e-04, 1.2668e-05, -1.64704e-06),
    9: (-1.03946, 1.50242e-02, -1.92394e-03, 6.5584e-04, 1.49573e-05, 5.08835e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8432622B2/embodiment-1")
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
