"""US9261675B2/example-1: miniature camera lens, 5 elements, 3.782 mm, f/2.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.782 / 2.26
HALF_FIELD = 37.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.18, None),  # 1: stop
    (1.525, 0.532, (1.544, 55.57)),
    (-8.571, 0.067, None),
    (-4.932, 0.239, (1.639, 23.25)),
    (5.899, 0.307, None),  # 5
    (6.157, 0.261, (1.639, 23.25)),
    (6.731, 0.456, None),
    (-1.621, 0.502, (1.535, 55.66)),
    (-0.805, 0.343, None),
    (-11.806, 0.377, (1.535, 55.66)),  # 10
    (1.378, 0.3, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.847, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.1968, -3.519e-02, 6.053e-02, -2.964e-01, 4.222e-01, -3.53e-01, 5.217e-02),
    3: (0.0, -9.821e-02, 5.79e-01, -1.88e+00, 3.545e+00, -3.839e+00, 1.659e+00),
    4: (0.0, -7.731e-02, 9.148e-01, -2.703e+00, 4.982e+00, -5.225e+00, 2.233e+00),
    5: (-8.601, -1.138e-01, 4.972e-01, -1.389e+00, 2.368e+00, -2.548e+00, 1.019e+00),
    6: (0.0, -3.901e-01, 1.254e-01, -7.86e-01, 1.428e+00, -1.258e+00, 4.887e-01),
    7: (0.0, -2.385e-01, 5.487e-02, -1.498e-01, 1.81e-01, 1.414e-02, 1.849e-02),
    8: (0.0, -1.686e-02, 1.942e-01, -9.925e-02, -1.31e-01, 2.003e-01, -7.832e-02),
    9: (-2.382, -1.055e-01, 8.526e-02, 8.221e-03, 1.73e-02, -2.461e-02, 5.025e-03),
    10: (0.0, -2.935e-02, -1.856e-02, 1.086e-02, -2.562e-03, 3.97e-04, -3.176e-05),
    11: (-10.01, -8.198e-02, 2.88e-02, -1.036e-02, 2.194e-03, -2.529e-04, 9.651e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9261675B2/example-1")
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
