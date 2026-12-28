"""US7965455B2/example-10: miniature camera lens, 4 elements, 5.1 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 5.1 / 4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.03, None),  # 1: stop
    (2.58, 0.732, (1.553, 71.7)),
    (-14.655, 0.336, None),
    (-344.136, 0.5, (1.632, 23)),
    (6.157, 0.7, None),  # 5
    (-2.573, 1.068, (1.53, 55.8)),
    (-1.281, 0.1, None),
    (5.433, 0.85, (1.53, 55.8)),
    (1.351, 0.85, None),
    (INF, 0.145, (1.518, 64.1)),  # 10
    (INF, 0.939, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-11.15, 6.062e-02, -6.006e-02, 2.032e-02, -8.936e-03, 0.0, 0.0, 0.0),
    3: (9.485, -4.818e-02, -8.611e-03, -3.694e-03, -2.25e-03, 0.0, 0.0, 0.0),
    4: (0.0, -2.163e-02, -9.582e-04, 1.788e-02, -4.822e-03, 0.0, 0.0, 0.0),
    5: (1.361, 1.382e-02, -2.489e-03, 7.942e-03, 3.891e-05, 0.0, 0.0, 0.0),
    6: (1.397, 3.563e-02, -1.458e-02, 1.167e-04, -5.727e-04, 0.0, 0.0, 0.0),
    7: (-4.117, -6.274e-02, 3.581e-02, -1.595e-02, 5.514e-03, -1.917e-03, 5.22e-04, -5.727e-05),
    8: (0.0, -5.756e-02, 1.463e-02, -3.005e-03, 3.635e-04, -1.774e-05, 0.0, 0.0),
    9: (-6.45, -3.08e-02, 5.432e-03, -8.12e-04, 5.911e-05, -1.871e-06, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US7965455B2/example-10")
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
