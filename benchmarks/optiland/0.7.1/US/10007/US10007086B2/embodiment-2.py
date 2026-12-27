"""US10007086B2/embodiment-2: wide-angle lens, 8 elements, 2.27 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.27 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.04, 1.037, (1.804, 46.6)),  # 1
    (2.158, 1.989, None),
    (-17.784, 0.6, (1.804, 46.6)),
    (4.748, 0.134, None),
    (7.469, 2.548, (1.959, 17.5)),  # 5
    (-11.851, 0.1, None),
    (INF, 0.1, None),  # 7: stop
    (14.046, 2.102, (1.729, 54.7)),
    (-4.571, 0.1, None),
    (-6.343, 0.6, (1.959, 17.5)),  # 10
    (12.201, 0.1, None),
    (11.628, 2.49, (1.772, 49.6)),
    (-8.425, 0.1, None),
    (7.078, 1.901, (1.729, 54.7)),
    (59.625, 0.1, None),  # 15
    (5.528, 0.8, (1.544, 55.9)),
    (8.984, 1.5, None),
    (INF, 0.4, (1.517, 64.2)),
    (INF, 2.001, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    16: (1.2214, -6.106e-04, 4.4153e-04, -6.2052e-06, -3.7246e-06, 2.9846e-08),
    17: (7.2932, 3.2375e-03, 1.9146e-04, 9.6665e-05, -1.2434e-05, 4.6206e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10007086B2/embodiment-2")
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
