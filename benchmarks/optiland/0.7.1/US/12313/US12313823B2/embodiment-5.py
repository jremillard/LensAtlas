"""US12313823B2/embodiment-5: wide-angle lens, 5 elements, 0.86 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 0.86 / 2.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -8.233, None),  # 1: stop
    (13.464, 1.0, (1.7125, 50.02)),
    (2.941, 2.315, None),
    (-3.06, 1.042, (1.544, 55.9)),
    (2.999, 2.677, None),  # 5
    (3.339, 1.247, (1.8697, 29.9)),
    (-6.53, 0.334, None),
    (3.446, 0.815, (1.6613, 76.27)),
    (0.626, 0.0, None),
    (0.626, 1.645, (1.544, 55.9)),  # 10
    (-2.746, 0.5, None),
    (INF, 0.4, (1.5233, 54.52)),
    (INF, 0.3, None),
    (INF, 0.4, (1.5168, 64.17)),
    (INF, 0.199, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    4: (-47.071, 3.0611e-02, -6.6133e-03, 1.9298e-04, 2.4398e-04, -5.9518e-05, 6.0128e-06, -2.3539e-07),
    5: (2.1906, 1.9822e-01, -2.2371e-01, 2.4851e-01, -1.8754e-01, 8.2815e-02, -1.8832e-02, 1.6342e-03),
    8: (0.24244, -5.3074e-02, 4.8626e-02, -1.2358e-01, 1.8772e-01, -1.5125e-01, 5.7395e-02, -8.3677e-03),
    9: (-0.75973, -2.3356e-01, 6.7644e-02, 1.3177e-01, -6.8367e-01, 9.6251e-01, -6.0045e-01, 1.352e-01),
    10: (-0.75973, -2.3356e-01, 6.7644e-02, 1.3177e-01, -6.8367e-01, 9.6251e-01, -6.0045e-01, 1.352e-01),
    11: (-7.2671, 4.7968e-02, -1.1986e-01, 2.1027e-01, -1.9767e-01, 1.0371e-01, -2.8589e-02, 3.1232e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12313823B2/embodiment-5")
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
