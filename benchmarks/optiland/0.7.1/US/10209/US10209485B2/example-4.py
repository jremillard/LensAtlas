"""US10209485B2/example-4: miniature camera lens, 4 elements, 2.5 mm, f/2.1. Optiland 0.7.1.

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
    (INF, -0.126, None),  # 1: stop
    (1.149, 0.429, (1.5443, 55.86)),
    (3.845, 0.312, None),
    (-4.009, 0.205, (1.6503, 21.54)),
    (-13.683, 0.169, None),  # 5
    (-2.895, 0.661, (1.5348, 55.66)),
    (-0.73, 0.044, None),
    (2.508, 0.435, (1.5348, 55.66)),
    (0.654, 0.271, None),
    (INF, 0.21, (1.5168, 64.2)),  # 10
    (INF, 0.584, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 1.097e-02, -2.031e-01, 8.869e-01, -1.961e+00, 0.0, 0.0, 0.0),
    3: (0.0, -7.734e-02, -4.961e-01, 6.684e-01, -1.875e+00, -3.164e+00, 5.54e+00, 0.0),
    4: (0.0, -5.25e-01, -1.055e+00, 3.316e+00, -9.032e+00, 1.268e+01, 0.0, 0.0),
    5: (45.11, -1.88e-01, -6.153e-01, 1.779e+00, -2.449e+00, 3.517e+00, -7.234e-01, 0.0),
    6: (0.0, 3.521e-01, -5.472e-01, 6.198e-01, -3.406e-01, 4.21e-02, 2.018e-03, 0.0),
    7: (-3.913, -2.534e-01, 5.865e-01, -8.981e-01, 1.319e+00, -1.106e+00, 4.453e-01, -6.954e-02),
    8: (0.0, -5.003e-01, 4.381e-01, -3.908e-01, 2.952e-01, -1.321e-01, 3.042e-02, -2.829e-03),
    9: (-4.785, -2.374e-01, 2.116e-01, -1.574e-01, 7.79e-02, -2.393e-02, 4.046e-03, -2.831e-04),
}  # fmt: skip

ELEMENTS = {2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10209485B2/example-4")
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
