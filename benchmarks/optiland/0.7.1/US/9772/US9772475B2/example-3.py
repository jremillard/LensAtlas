"""US9772475B2/example-3: miniature camera lens, 7 elements, 5.79 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 5.79 / 2.2
HALF_FIELD = 39.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.165, 0.393, (1.5346, 56.1)),  # 1
    (-13.697, 0.064, None),  # 2: stop
    (-12.318, 0.25, (1.6355, 23.9)),
    (-37.287, 0.027, None),
    (20.086, 0.576, (1.5346, 56.1)),  # 5
    (-104.86, 0.93, None),
    (-2.544, 0.337, (1.6355, 23.9)),
    (-5.479, 0.04, None),
    (4.743, 0.773, (1.5346, 56.1)),
    (6.006, 0.178, None),  # 10
    (2.656, 1.18, (1.5346, 56.1)),
    (11.041, 0.842, None),
    (3.699, 1.231, (1.5346, 56.1)),
    (1.881, 0.6, None),
    (INF, 0.21, (1.5168, 64.2)),  # 15
    (INF, 0.507, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -1.094e-02, -4.386e-03, -5.344e-04, 1.609e-04, -3.619e-05, -1.86e-05, 9.232e-06),
    2: (0.0, 2.101e-02, -4.684e-02, 2.797e-02, -8.624e-03, 1.14e-03, 3.033e-05, -1.788e-05),
    3: (0.0, 5.345e-02, -6.616e-02, 3.609e-02, -1.125e-02, 1.945e-03, -3.35e-05, -3.693e-05),
    4: (0.0, 5.127e-02, -4.407e-02, 1.677e-02, -3.111e-03, 3.625e-05, 1.95e-04, -4.313e-05),
    5: (0.0, 1.904e-02, -1.314e-02, 7.05e-03, -1.111e-03, 7.178e-05, -2.641e-05, 4.362e-06),
    6: (0.0, -2.231e-02, 2.784e-03, 1.788e-03, -6.986e-04, 7.193e-05, 2.267e-06, -4.848e-07),
    7: (0.0, -1.632e-02, 4.605e-03, 3.685e-03, -9.116e-04, -1.098e-04, 1.8e-05, 4.218e-06),
    8: (0.0, -3.033e-02, 8.741e-03, -6.101e-04, 3.569e-04, -1.586e-04, 8.677e-06, 2.027e-06),
    9: (0.0, -1.129e-02, 7.423e-04, -2.441e-05, -3.801e-06, -9.774e-06, 1.742e-06, -1.832e-07),
    10: (0.0, -2.23e-02, -3.067e-04, 1.75e-04, -1.477e-05, -1.374e-06, -5.129e-07, 5.729e-08),
    11: (0.0, -2.974e-02, -1.253e-04, -1.675e-04, -3.67e-05, 4.57e-08, 4.003e-07, -3.68e-08),
    12: (0.0, 9.254e-03, -3.571e-03, 3.443e-04, -6.766e-06, -3.424e-07, -1.826e-08, 2.515e-09),
    13: (0.0, -6.145e-02, 5.587e-03, -1.488e-04, -1.563e-06, -3.59e-08, -5.686e-09, 4.612e-10),
    14: (-3.649, -2.336e-02, 2.89e-03, -2.031e-04, 5.199e-06, 1.752e-07, -1.298e-08, 2.02e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9772475B2/example-3")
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
