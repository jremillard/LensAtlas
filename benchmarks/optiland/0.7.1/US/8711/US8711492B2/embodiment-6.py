"""US8711492B2/embodiment-6: wide-angle lens, 6 elements, 2.66 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.66 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (19.053, 1.346, (1.713, 53.9)),  # 1
    (2.101, 1.907, None),
    (10.922, 3.895, (1.847, 23.8)),
    (7.979, 0.108, None),
    (INF, 0.1, None),  # 5: stop
    (37.736, 1.557, (1.516, 64.1)),
    (-3.932, 0.1, None),
    (-78.125, 2.527, (1.729, 54.7)),
    (-4.94, 0.762, None),
    (16.905, 0.692, (1.847, 23.8)),  # 10
    (3.947, 0.01, None),
    (3.947, 2.718, (1.729, 54.7)),
    (-34.505, 1.2, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.5, None),  # 15
    (INF, 0.55, (1.517, 64.2)),
    (INF, 1.727, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (5.9878, 3.4568e-04, -5.3386e-06, -1.9124e-07, 3.6428e-09),
    2: (-0.24518, -1.7519e-03, 2.953e-04, 2.009e-06, -5.0397e-07),
    3: (-3.3545, -3.6517e-04, 3.5571e-05, 1.3231e-05, -2.6401e-06),
    4: (5.4478, 2.2137e-03, -4.2844e-04, -3.0429e-04, 2.5803e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8711492B2/embodiment-6")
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
