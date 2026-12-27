"""US9244254B2/example-5: miniature camera lens, 3 elements, 2.54 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.54 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.014, 0.516, (1.5346, 56.1)),  # 1: stop
    (1.737, 0.206, None),
    (-66.072, 0.32, (1.5346, 56.1)),
    (-7.586, 0.401, None),
    (1.816, 0.834, (1.5346, 56.1)),  # 5
    (1.775, 0.12, None),
    (INF, 0.15, (1.5168, 64.2)),
    (INF, 0.577, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 5.07e-02, 6.298e-01, -3.426e+00, -1.689e+01, 8.129e+01, 3.015e+02, -1.175e+03),
    2: (0.0, -3.556e-02, 3.876e-01, 3.229e+00, -1.028e+01, -2.119e+01, 1.38e+02, -1.51e+02),
    3: (0.0, -1.002e+00, 4.153e+00, -1.689e+01, 3.589e+01, -1.958e+01, 1.054e+01, -6.462e+01),
    4: (0.0, -1.053e+00, 2.855e+00, -7.483e+00, 1.004e+01, -2.327e+00, 1.869e+00, -3.86e+00),
    5: (0.0, -6.588e-01, 3.478e-01, -1.78e-01, -2.327e-01, 3.026e-01, 1.966e-02, -6.249e-02),
    6: (0.0, -2.639e-01, 2.456e-02, 2.993e-02, -1.217e-02, -7.583e-03, 5.34e-03, -9.198e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9244254B2/example-5")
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
