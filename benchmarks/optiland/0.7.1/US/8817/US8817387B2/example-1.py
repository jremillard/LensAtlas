"""US8817387B2/example-1: wide-angle lens, 4 elements, 2 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (32.33, 0.8, (1.593, 68.6)),  # 1
    (2.15, 1.5, None),
    (-5.42, 2.0, (1.531, 56)),
    (-2.38, 0.3, None),
    (INF, 0.05, None),  # 5: stop
    (3.97, 1.5, (1.531, 56)),
    (-1.62, 0.2, None),
    (9.13, 0.5, (1.621, 24)),
    (1.8, 1.0, None),
    (INF, 0.35, (1.516, 64.1)),  # 10
    (INF, 1.08, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -4.469e-02, -1.383e-03, 8.312e-04, 6.779e-04),
    4: (-5.0, -4.687e-02, 1.569e-02, 0.0, 0.0),
    6: (0.0, -2.545e-02, 3.733e-03, 4.286e-03, -1.096e-02),
    7: (-0.85, 2.893e-02, -1.226e-02, -5.113e-03, 2.004e-04),
    8: (-0.5, -1.136e-02, -1.067e-02, -6.037e-03, 0.0),
    9: (-1.0, -2.118e-02, -1.123e-03, -1.726e-03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8817387B2/example-1")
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
