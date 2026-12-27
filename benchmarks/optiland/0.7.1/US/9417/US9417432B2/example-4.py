"""US9417432B2/example-4: miniature camera lens, 5 elements, 4.575 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.575 / 2.04
HALF_FIELD = 38.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.35, None),  # 1: stop
    (1.9, 0.71, (1.5438, 55.57)),
    (30.266, 0.063, None),
    (5.194, 0.2, (1.6349, 23.97)),
    (2.218, 0.532, None),  # 5
    (17.178, 0.729, (1.5346, 56.16)),
    (-27.434, 0.606, None),
    (64.334, 0.658, (1.5348, 55.66)),
    (-1.994, 0.471, None),
    (-10.384, 0.5, (1.5348, 55.66)),  # 10
    (1.628, 0.32, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.557, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 1.933e-03, 9.998e-03, -1.509e-02, 1.595e-02, -6.014e-03, 0.0, 0.0),
    3: (0.0, -9.289e-02, 2.24e-01, -2.319e-01, 1.151e-01, -2.569e-02, 0.0, 0.0),
    4: (0.0, -2.18e-01, 4.126e-01, -4.042e-01, 1.9e-01, -3.645e-02, 0.0, 0.0),
    5: (0.0, -1.453e-01, 2.603e-01, -2.298e-01, 1.038e-01, -1.473e-02, 0.0, 0.0),
    6: (0.0, -4.943e-02, -9.577e-03, 2.753e-02, -2.147e-02, 6.679e-03, 0.0, 0.0),
    7: (0.0, -3.596e-02, -3.545e-02, 3.221e-02, -1.469e-02, 2.891e-03, 0.0, 0.0),
    8: (0.0, 4.952e-02, -4.551e-02, 1.558e-02, -3.504e-03, 3.413e-04, 0.0, 0.0),
    9: (-4.171, 8.619e-02, -5.598e-02, 1.869e-02, -3.226e-03, 2.747e-04, -9.097e-06, 0.0),
    10: (0.0, -5.205e-02, -1.866e-02, 1.6e-02, -3.837e-03, 4.479e-04, -2.627e-05, 6.217e-07),
    11: (-6.111, -5.693e-02, 1.596e-02, -3.333e-03, 4.805e-04, -4.723e-05, 2.674e-06, -6.203e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9417432B2/example-4")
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
