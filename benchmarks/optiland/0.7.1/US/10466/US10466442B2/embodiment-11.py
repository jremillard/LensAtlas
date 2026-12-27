"""US10466442B2/embodiment-11: telephoto lens, 4 elements, 3.51 mm, f/2.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 780.0
STOP = 1
EPD = 3.51 / 2.27

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.02, None),  # 1: stop
    (INF, 0.338, (1.451, 67.8)),
    (INF, 0.02, None),
    (INF, 0.429, (1.508, 64.2)),
    (INF, 0.104, None),  # 5
    (2.47, 0.78, (1.966, 25.5)),
    (8.444, 0.039, None),
    (0.893, 0.462, (1.634, 20.4)),
    (0.724, 0.71, None),
    (-1.442, 0.26, (1.634, 20.4)),  # 10
    (-2.525, 0.41, None),
    (-1.396, 0.59, (1.634, 20.4)),
    (-0.888, 0.26, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-0.74042, 8.8605e-02, 5.1599e-02, -4.1526e-02, 1.2006e-01, -1.9812e-01),
    9: (-1.2715, 2.7277e-01, -5.1685e-01, 2.0548e+00, -1.0372e+01, 1.0396e+01),
    10: (1.756, 3.6057e-01, -1.1735e+00, 1.0126e+01, -8.3069e+01, 1.4602e+02),
    11: (-99.0, 2.0717e-01, 5.3062e+00, -1.4663e+01, 3.3331e+01, -2.6725e+01),
    12: (-0.15505, 2.0516e-01, 5.4615e-01, 2.3283e-01, -5.9584e-01, 1.1704e-02),
    13: (-0.61244, -2.984e-02, -4.7154e-01, 2.097e+00, -4.135e+00, 3.0392e+00),
}  # fmt: skip

ELEMENTS = {1: 6, 2: 8, 3: 10, 4: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10466442B2/embodiment-11")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
