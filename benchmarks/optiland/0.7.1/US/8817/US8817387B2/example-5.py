"""US8817387B2/example-5: wide-angle lens, 4 elements, 2.11 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.11 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (18.62, 0.88, (1.593, 68.6)),  # 1
    (1.97, 2.0, None),
    (-7.44, 2.9, (1.531, 56)),
    (-2.59, 0.33, None),
    (INF, 0.06, None),  # 5: stop
    (11.24, 2.2, (1.618, 63.4)),
    (-1.66, 0.6, (1.847, 23.8)),
    (-3.05, 0.4, None),
    (INF, 0.8, (1.516, 64.1)),
    (INF, 3.13, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.5, -1.844e-02, 7.22e-04, -1.094e-03, 8.869e-05),
    4: (-5.0, -2.486e-02, 2.156e-03, 1e-04, 0.0),
    6: (-0.85, 6.933e-03, -3.864e-03, 1.831e-03, -2.011e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 7}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8817387B2/example-5")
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
