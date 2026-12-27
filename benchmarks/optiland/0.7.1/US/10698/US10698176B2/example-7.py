"""US10698176B2/example-7: wide-angle lens, 4 elements, 2.17 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 2.17 / 3

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.088, 0.4, (1.5348, 55.7)),  # 1
    (1.381, 0.827, None),
    (-7.284, 2.172, (1.5348, 55.7)),
    (-4.814, 0.088, None),  # 4: stop
    (INF, 0.981, None),  # 5
    (1.775, 1.181, (1.5348, 55.7)),
    (-2.781, 0.05, None),
    (-5.925, 0.4, (1.6503, 21.5)),
    (22.508, 0.6, None),
    (INF, 0.21, (1.5168, 64.2)),  # 10
    (INF, 1.895, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -3.25e-02, -8.56e-03, 1.764e-03, -1.525e-03),
    4: (5.674, -3.88e-02, 1.345e-02, 1.631e-02, -6.53e-02),
    6: (0.0, -4.063e-02, -2.792e-03, -1.631e-03, 1.357e-04),
    7: (1.369, -6.472e-02, 1.315e-02, 3.065e-03, 6.413e-04),
    8: (0.0, -1.063e-01, 2.527e-02, -6.042e-03, 3.765e-03),
    9: (0.0, -5.4e-03, 3.82e-03, -1.237e-03, 4.962e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10698176B2/example-7")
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
