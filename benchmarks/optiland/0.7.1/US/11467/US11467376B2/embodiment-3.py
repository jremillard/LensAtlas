"""US11467376B2/embodiment-3: telephoto lens, 4 elements, 28.51 mm, f/3.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 28.51 / 3.56

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.299, 2.14, (1.835, 42.7)),  # 1
    (13.445, 0.05, (1.485, 53.2)),
    (13.445, 0.984, (1.847, 23.8)),
    (6.881, 1.188, None),
    (-29.775, 1.256, (1.497, 81.3)),  # 5
    (-12.194, -0.471, None),
    (INF, 5.471, None),  # 7: stop
    (INF, 13.007, (1.741, 52.7)),
    (INF, 1.0, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 8.634, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    5: (0.0, -1.2064e-03, -1.8962e-06, 4.6904e-06, -9.7443e-07, 1.4688e-07, -1.062e-08, 3.0104e-10),
    6: (0.0, -6.9143e-04, -2.1176e-05, 1.3651e-05, -2.6511e-06, 3.1621e-07, -1.9557e-08, 4.9278e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 3: 3, 4: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11467376B2/embodiment-3")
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
