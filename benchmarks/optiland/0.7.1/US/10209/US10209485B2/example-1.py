"""US10209485B2/example-1: miniature camera lens, 4 elements, 2.5 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.5 / 2.1
HALF_FIELD = 42.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.15, None),  # 1: stop
    (1.104, 0.428, (1.5443, 55.86)),
    (3.005, 0.332, None),
    (-7.371, 0.2, (1.6503, 21.54)),
    (-28.109, 0.191, None),  # 5
    (-1.931, 0.6, (1.5348, 55.66)),
    (-0.697, 0.036, None),
    (2.361, 0.447, (1.5348, 55.66)),
    (0.66, 0.232, None),
    (INF, 0.21, (1.5168, 64.2)),  # 10
    (INF, 0.614, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 2.672e-02, -1.127e-01, 5.258e-01, -8.809e-01, 0.0, 0.0, 0.0),
    3: (0.0, -4.268e-03, -4.674e-01, 1.381e+00, -3.296e+00, 5.946e-01, 0.0, 0.0),
    4: (0.0, -3.875e-01, -1.485e+00, 3.42e+00, -6.712e+00, 7.042e+00, 0.0, 0.0),
    5: (-9.778, -2.667e-02, -1.27e+00, 2.595e+00, -2.805e+00, 1.267e+00, 2.439e+00, 0.0),
    6: (0.0, 5.595e-01, -8.03e-01, 6.128e-01, -1.774e-01, -7.912e-03, 0.0, 0.0),
    7: (-4.016, -2.912e-01, 7.065e-01, -9.996e-01, 1.318e+00, -1.089e+00, 4.514e-01, -7.367e-02),
    8: (0.0, -4.937e-01, 4.315e-01, -3.89e-01, 2.94e-01, -1.318e-01, 3.04e-02, -2.822e-03),
    9: (-5.205, -2.377e-01, 2.1e-01, -1.57e-01, 7.757e-02, -2.371e-02, 3.981e-03, -2.761e-04),
}  # fmt: skip

ELEMENTS = {2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10209485B2/example-1")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
