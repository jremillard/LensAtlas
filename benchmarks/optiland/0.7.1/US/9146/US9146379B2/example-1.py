"""US9146379B2/example-1: miniature camera lens, 3 elements, 2.36 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.36 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.061, 0.411, (1.5346, 56.1)),  # 1: stop
    (2.805, 0.207, None),
    (-20.713, 0.235, (1.5346, 56.1)),
    (-8.296, 0.369, None),
    (2.028, 0.819, (1.5346, 56.1)),  # 5
    (1.697, 0.1, None),
    (INF, 0.15, (1.5168, 64.2)),
    (INF, 0.569, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -1.203e-01, 1.076e+00, -3.66e+00, -2.154e+01, 8.856e+01, 2.153e+02, -9.584e+02),
    2: (0.0, -1.283e-01, -1.004e+00, 5.314e+00, -2.064e+01, -1.377e+01, 1.811e+02, -2.983e+02),
    3: (0.0, -8.391e-01, 2.869e+00, -1.517e+01, 4.288e+01, -2.87e+01, -4.285e+01, -2.568e+01),
    4: (0.0, -8.826e-01, 2.64e+00, -6.575e+00, 1.181e+01, 3.318e-01, 8.196e+00, -3.03e+01),
    5: (0.0, -6.562e-01, 3.162e-01, -1.967e-01, -1.377e-01, 3.307e-01, 2.126e-03, -8.356e-02),
    6: (0.0, -2.751e-01, 5.633e-02, 1.209e-02, -1.403e-02, -4.773e-03, 5.395e-03, -1.123e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9146379B2/example-1")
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
