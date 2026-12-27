"""US9798105B2/embodiment-4: wide-angle lens, 4 elements, 2.28 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.28 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (28.462, 2.322, (1.535, 56.3)),  # 1
    (3.156, 1.896, None),
    (-5.414, 2.4, (1.66, 20.4)),
    (19.505, 0.086, None),
    (INF, 0.105, None),  # 5: stop
    (1.555, 1.21, (1.535, 56.3)),
    (-1.239, 0.099, None),
    (64.253, 0.397, (1.634, 23.8)),
    (1.591, 0.4, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.25, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 1.779, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-22.193, 6.458e-03, -3.5545e-04, 7.9016e-06, -4.6917e-08, 0.0),
    2: (-16.814, 7.9733e-02, -1.1795e-02, 2.0732e-03, 0.0, 0.0),
    3: (-1.0, -8.9561e-03, -5.7226e-03, 1.7703e-03, -1.7117e-04, 0.0),
    4: (50.0, -1.3848e-01, 1.6889e-01, -1.1851e-01, 4.9522e-02, 0.0),
    6: (-3.0552, -1.0762e-01, 9.7014e-02, -9.5554e-02, 0.0, 0.0),
    7: (-1.7428, 2.5865e-02, -1.227e-01, 8.9847e-02, -4.0775e-02, 0.0),
    8: (1.9139, -1.6951e-01, 1.092e-01, -2.6559e-02, 7.4157e-03, 3.1663e-04),
    9: (-7.7905, -5.4104e-02, 8.3962e-02, -3.4515e-02, 1.3348e-02, -2.1324e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9798105B2/embodiment-4")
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
