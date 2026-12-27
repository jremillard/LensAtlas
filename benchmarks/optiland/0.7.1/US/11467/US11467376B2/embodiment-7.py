"""US11467376B2/embodiment-7: telephoto lens, 3 elements, 28.24 mm, f/3.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 28.24 / 3.53

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.29, 2.131, (1.85, 32.3)),  # 1
    (-44.642, 0.058, None),
    (-37.375, 0.7, (1.847, 23.8)),
    (9.781, 1.321, None),
    (-8.165, 0.917, (1.587, 28.3)),  # 5
    (-7.29, -0.66, None),
    (INF, 5.66, None),  # 7: stop
    (INF, 13.007, (1.772, 49.6)),
    (INF, 1.0, None),
    (INF, 0.21, (1.517, 64.2)),  # 10
    (INF, 9.699, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    5: (0.0, 7.074e-04, -2.0485e-04, 9.6562e-05, -1.9283e-05, 2.1112e-06, -1.1916e-07, 2.7052e-09),
    6: (0.0, 1.0163e-03, -2.1348e-04, 9.5609e-05, -1.8725e-05, 2.0179e-06, -1.1211e-07, 2.5069e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11467376B2/embodiment-7")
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
