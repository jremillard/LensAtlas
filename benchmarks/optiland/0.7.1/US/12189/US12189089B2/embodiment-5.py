"""US12189089B2/embodiment-5: wide-angle lens, 7 elements, 2.45 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.45 / 2.25
HALF_FIELD = 64.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.285, 0.448, (1.544, 56.11)),  # 1
    (-93.733, 0.534, None),
    (5.0, 0.303, (1.567, 37.4)),
    (4.5, 0.113, None),
    (INF, 0.009, None),  # 5: stop
    (12.536, 0.835, (1.535, 55.75)),
    (-1.32, 0.06, None),
    (3.744, 0.319, (1.661, 20.38)),
    (1.951, 0.416, None),
    (-4.761, 1.194, (1.544, 56.11)),  # 10
    (-0.982, 0.06, None),
    (-14.458, 0.45, (1.635, 23.9)),
    (-5.42, 0.06, None),
    (-14.974, 0.404, (1.635, 23.9)),
    (1.468, 0.527, None),  # 15
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.464, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-2.861, 2.125e-01, -1.953e-01, 2.018e-01, -1.704e-01, 1.058e-01, -4.49e-02, 1.217e-02, -1.884e-03, 1.259e-04),
    2: (99.0, 3.27e-01, -5.74e-01, 1.875e+00, -4.739e+00, 8.101e+00, -8.853e+00, 5.91e+00, -2.186e+00, 3.413e-01),
    3: (3.652, 4.043e-02, -6.537e-01, 4.178e+00, -1.856e+01, 5.62e+01, -1.125e+02, 1.417e+02, -1.011e+02, 3.1e+01),
    4: (-29.97, 4.065e-02, -5.074e-01, 8.29e+00, -7.803e+01, 4.539e+02, -1.637e+03, 3.591e+03, -4.396e+03, 2.31e+03),
    6: (12.85, -5.14e-02, -3.244e-01, 4.935e+00, -4.269e+01, 2.135e+02, -6.409e+02, 1.137e+03, -1.088e+03, 4.293e+02),
    7: (-1.56, -1.463e-01, 2.274e-01, -1.385e+00, 6.1e+00, -1.733e+01, 2.965e+01, -2.964e+01, 1.565e+01, -3.269e+00),
    8: (-10.27, -1.894e-01, 1.906e-01, -2.766e-01, 4.148e-01, -5.008e-01, 4.366e-01, -2.638e-01, 9.731e-02, -1.607e-02),
    9: (-7.827, -4.406e-02, -2.051e-02, 1.06e-01, -1.737e-01, 1.751e-01, -1.134e-01, 4.498e-02, -9.899e-03, 9.18e-04),
    10: (3.099, 3.606e-02, 4.501e-02, -9.141e-02, 1.246e-01, -1.128e-01, 6.44e-02, -2.218e-02, 4.219e-03, -3.418e-04),
    11: (-1.002, 2.778e-01, -3.82e-01, 4.613e-01, -4.595e-01, 3.332e-01, -1.576e-01, 4.531e-02, -7.126e-03, 4.676e-04),
    12: (-99.0, 1.424e-02, 3.364e-02, -7.787e-02, 5.581e-02, -2.963e-02, 1.251e-02, -3.633e-03, 6.065e-04, -4.269e-05),
    13: (3.516, -7.955e-02, 1.913e-01, -1.76e-01, 8.397e-02, -2.353e-02, 4.044e-03, -4.207e-04, 2.439e-05, -6.06e-07),
    14: (7.754, 1.846e-02, -9.537e-02, 7.093e-02, -2.554e-02, 5.4e-03, -7.066e-04, 5.656e-05, -2.547e-06, 4.955e-08),
    15: (-2.027, -1.016e-01, 1.436e-02, 7.221e-03, -4.389e-03, 1.109e-03, -1.596e-04, 1.346e-05, -6.169e-07, 1.185e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12189089B2/embodiment-5")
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
