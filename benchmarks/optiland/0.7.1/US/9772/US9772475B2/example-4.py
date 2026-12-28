"""US9772475B2/example-4: miniature camera lens, 7 elements, 6.37 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 6.37 / 2.1
HALF_FIELD = 38.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.767, 0.626, (1.5346, 56.1)),  # 1
    (-54.068, 0.08, None),  # 2: stop
    (-11.579, 0.254, (1.6355, 23.9)),
    (-33.982, 0.03, None),
    (13.11, 0.578, (1.5346, 56.1)),  # 5
    (-34.097, 1.08, None),
    (-2.595, 0.531, (1.6355, 23.9)),
    (-5.34, 0.071, None),
    (8.461, 0.67, (1.5346, 56.1)),
    (20.39, 0.396, None),  # 10
    (3.908, 0.726, (1.5346, 56.1)),
    (-53.272, 0.892, None),
    (-100.605, 0.96, (1.5346, 56.1)),
    (3.071, 0.45, None),
    (INF, 0.21, (1.5168, 64.2)),  # 15
    (INF, 0.616, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -9.25e-03, -4.217e-03, -1.604e-04, 1.137e-04, -9.526e-05, -2.606e-05, 1.481e-05),
    2: (0.0, 1.2e-02, -4.517e-02, 2.779e-02, -8.608e-03, 1.105e-03, 3.494e-05, -1.162e-05),
    3: (0.0, 5.142e-02, -6.318e-02, 3.517e-02, -1.13e-02, 1.884e-03, -2.973e-05, -2.281e-05),
    4: (0.0, 5.179e-02, -4.356e-02, 1.625e-02, -3.173e-03, 3.828e-06, 1.945e-04, -3.704e-05),
    5: (0.0, 1.451e-02, -1.389e-02, 7.26e-03, -1.099e-03, 1.207e-04, -3.821e-05, 4.104e-06),
    6: (0.0, -1.623e-02, 3.82e-03, 1.098e-03, -4.868e-04, 5.218e-05, -1.199e-06, 3.269e-09),
    7: (0.0, -1.079e-02, 4.811e-03, 2.115e-03, -3.571e-04, -1.688e-04, 9.883e-06, 6.453e-06),
    8: (0.0, -2.524e-02, 9.124e-03, -5.58e-04, 2.475e-04, -1.174e-04, 9.584e-06, 1.122e-06),
    9: (0.0, -1.863e-02, 1.062e-05, -2.786e-04, -4.143e-06, -1.028e-05, 1.506e-06, -6.955e-07),
    10: (0.0, -1.545e-02, -3.165e-03, 1.732e-04, 1.233e-05, -1.601e-06, -1.334e-06, -3.675e-09),
    11: (0.0, -1.712e-02, 7.142e-05, -2.383e-04, -2.02e-05, 4.869e-06, 2.348e-07, -5.874e-08),
    12: (0.0, 5.335e-03, -2.69e-03, 1.764e-04, -1.881e-06, -8.073e-08, -4.802e-09, 1.438e-09),
    13: (0.0, -4.503e-02, 4.602e-03, -4.544e-05, -5.327e-06, -3.29e-07, -5.447e-09, 1.87e-09),
    14: (-6.853, -1.842e-02, 2.24e-03, -1.57e-04, 4.092e-06, 1.001e-07, -7.956e-09, 1.096e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9772475B2/example-4")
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
