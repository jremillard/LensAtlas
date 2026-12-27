"""US8345358B2/embodiment-4: miniature camera lens, 5 elements, 5 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.94127, 0.5, (1.544, 55.9)),  # 1
    (1.3714, 2.976, None),
    (5.7307, 0.502, (1.544, 55.9)),
    (23.8095, 0.05, None),
    (INF, 0.109, None),  # 5: stop
    (5.079, 2.073, (1.62, 60.3)),
    (-5.079, 0.55, None),
    (20.0, 0.6, (1.65, 21.4)),
    (3.1917, 0.347, None),
    (-38.4615, 0.583, (1.544, 55.9)),  # 10
    (-4.5299, 3.0, None),
    (INF, 0.3, (1.516, 64.1)),
    (INF, 2.151, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.71822, 1.50564e-03, 1.46424e-04, -5.95934e-05, 3.02944e-06, 0.0, 0.0),
    2: (-1.55203, 2.65024e-02, 2.29291e-03, 1.35079e-04, 3.55351e-05, 0.0, 0.0),
    3: (-0.672801, -4.66217e-03, 2.53702e-03, -9.49677e-04, 1.66026e-04, 0.0, 0.0),
    4: (-85.0842, -8.89413e-03, 2.3235e-03, -8.85654e-04, 1.72681e-04, 0.0, 0.0),
    8: (-87.2604, -4.82135e-02, 6.84826e-03, -9.04923e-04, 8.56167e-05, 2.41286e-05, -4.28322e-06),
    9: (-10.3828, -1.89238e-02, 1.48434e-03, 7.48503e-04, -5.45223e-05, 0.0, 0.0),
    10: (1.0, -8.82586e-03, 4.69088e-03, 4.87148e-04, -1.35961e-04, 0.0, 0.0),
    11: (-18.8095, -1.94206e-02, 9.14502e-03, -3.55597e-04, -8.16617e-05, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8345358B2/embodiment-4")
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
