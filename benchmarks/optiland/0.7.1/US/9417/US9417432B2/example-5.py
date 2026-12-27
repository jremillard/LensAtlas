"""US9417432B2/example-5: miniature camera lens, 5 elements, 4.565 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.565 / 2.04
HALF_FIELD = 38.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.35, None),  # 1: stop
    (1.97, 0.652, (1.5438, 55.57)),
    (56.036, 0.075, None),
    (5.685, 0.226, (1.6349, 23.97)),
    (2.253, 0.532, None),  # 5
    (18.792, 0.661, (1.5346, 56.16)),
    (-14.836, 0.659, None),
    (-28.478, 0.6, (1.5348, 55.66)),
    (-1.786, 0.475, None),
    (-10.487, 0.5, (1.5348, 55.66)),  # 10
    (1.618, 0.32, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.645, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 4.418e-03, 7.098e-03, -1.519e-02, 1.917e-02, -7.374e-03, 0.0, 0.0),
    3: (0.0, -4.897e-02, 1.12e-01, -8.796e-02, 2.813e-02, -5.751e-03, 0.0, 0.0),
    4: (0.0, -1.488e-01, 2.31e-01, -1.691e-01, 3.8e-02, 1.079e-03, 0.0, 0.0),
    5: (0.0, -1.11e-01, 1.666e-01, -1.115e-01, 2.672e-02, 3.291e-03, 0.0, 0.0),
    6: (0.0, -5.385e-02, 1.12e-02, -2.6e-03, 1.08e-03, 9.289e-04, 0.0, 0.0),
    7: (0.0, -3.392e-02, -3.502e-02, 3.196e-02, -1.542e-02, 3.435e-03, 0.0, 0.0),
    8: (0.0, 4.702e-02, -4.147e-02, 1.321e-02, -2.995e-03, 3.092e-04, 0.0, 0.0),
    9: (-3.674, 7.337e-02, -4.872e-02, 1.523e-02, -2.177e-03, 1.177e-04, -4.407e-07, 0.0),
    10: (0.0, -5.134e-02, -1.838e-02, 1.603e-02, -3.9e-03, 4.635e-04, -2.775e-05, 6.702e-07),
    11: (-6.142, -5.661e-02, 1.58e-02, -3.294e-03, 4.797e-04, -4.867e-05, 2.993e-06, -7.898e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9417432B2/example-5")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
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
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
