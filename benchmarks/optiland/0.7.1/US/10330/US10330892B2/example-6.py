"""US10330892B2/example-6: camera lens, 8 elements, 10.78 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 10.78 / 1.4
HALF_FIELD = 32.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.012, 1.441, (1.5443, 55.86)),  # 1
    (500.0, 0.182, None),
    (INF, 0.025, None),  # 3: stop
    (31.059, 0.947, (1.5348, 55.66)),
    (104.847, 0.033, None),  # 5
    (6.665, 0.621, (1.6503, 21.54)),
    (4.265, 0.879, None),
    (14.405, 1.516, (1.5348, 55.66)),
    (-158.049, 0.03, None),
    (8.339, 0.784, (1.5348, 55.66)),  # 10
    (7.732, 1.821, None),
    (-113.609, 1.485, (1.5443, 55.86)),
    (-6.401, 0.03, None),
    (33.865, 2.055, (1.6142, 25.58)),
    (10.413, 0.98, None),  # 15
    (9.443, 1.067, (1.5348, 55.66)),
    (4.104, 0.6, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.608, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -3.086e-04, -5.894e-05, 3.949e-06, -1.95e-07, 1.125e-09, 0.0, 0.0),
    2: (0.0, -1.119e-04, 5.614e-05, -3.523e-06, 5.667e-09, 0.0, 0.0, 0.0),
    4: (0.0, 1.145e-03, -2.107e-05, 2.641e-06, -2.871e-07, 6.407e-09, 0.0, 0.0),
    5: (0.0, 1.926e-04, -9.174e-06, -4.94e-06, 1.138e-07, 2.517e-09, 0.0, 0.0),
    6: (0.0, -8.542e-03, 8.311e-04, -5.645e-05, 1.774e-06, -1.678e-08, 0.0, 0.0),
    7: (0.0, -1.064e-02, 8.898e-04, -7.118e-05, 3.103e-06, -7.492e-08, 0.0, 0.0),
    8: (0.0, 6.364e-04, -2.378e-04, 1.354e-05, -4.16e-07, 0.0, 0.0, 0.0),
    9: (0.0, -1.035e-03, -1.291e-04, -8.13e-07, 2.915e-07, -4.761e-09, 0.0, 0.0),
    10: (0.0, -5.713e-03, -2.956e-05, -2.817e-06, 3.099e-07, 0.0, 0.0, 0.0),
    11: (0.0, -4.106e-03, -5.567e-05, 1.167e-06, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -5.672e-04, 1.634e-04, -2.484e-05, 6.637e-07, 0.0, 0.0, 0.0),
    13: (-2.119, 6.26e-08, 8.574e-05, -1.597e-05, 5.766e-07, 0.0, 0.0, 0.0),
    14: (0.0, -9.062e-04, -2.403e-05, -2.33e-05, 2.815e-06, -1.283e-07, 2.058e-09, 0.0),
    15: (0.0, -4.136e-04, -2.974e-04, 2.361e-05, -1.026e-06, 2.74e-08, -4.235e-10, 2.881e-12),
    16: (0.0, -8.951e-03, 1.626e-04, 1.011e-05, -4.948e-07, 8.047e-09, -4.607e-11, 0.0),
    17: (-4.03, -5.2e-03, 2.214e-04, -6.456e-06, 1.285e-07, -1.403e-09, 5.793e-12, 0.0),
}  # fmt: skip

ELEMENTS = {4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10330892B2/example-6")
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
