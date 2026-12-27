"""US9823439B2/example-7: miniature camera lens, 5 elements, 4.015 mm, f/2.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.015 / 2.09
HALF_FIELD = 38.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.306, None),  # 1: stop
    (1.452, 0.607, (1.5438, 55.57)),
    (6.566, 0.05, None),
    (13.775, 0.235, (1.6391, 23.25)),
    (3.959, 0.407, None),  # 5
    (-49.023, 0.305, (1.5348, 55.66)),
    (-21.904, 0.56, None),
    (70.555, 0.652, (1.5438, 55.57)),
    (-2.233, 0.075, None),
    (5.936, 0.59, (1.5348, 55.66)),  # 10
    (1.176, 0.5, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.463, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.249, 4.231e-02, 3.863e-02, -8.581e-02, 8.593e-02, -4.355e-02, -2.169e-02, 0.0),
    3: (0.0, -2.284e-01, 8.173e-02, 6.825e-01, -1.465e+00, 1.174e+00, -4.016e-01, 3.596e-02),
    4: (0.0, -2.614e-01, 3.963e-01, 3.717e-01, -1.309e+00, 1.151e+00, -2.889e-01, -4.053e-02),
    5: (-7.564, -4.462e-02, 4.093e-01, -8.499e-01, 2.844e+00, -5.997e+00, 6.432e+00, -2.624e+00),
    6: (0.0, -2.381e-01, 1.645e-01, -1.075e+00, 3.678e+00, -6.391e+00, 5.54e+00, -1.804e+00),
    7: (0.0, -2e-01, 8.782e-02, -5.079e-01, 1.357e+00, -1.787e+00, 1.198e+00, -3.057e-01),
    8: (-79.02, 1.344e-01, -1.837e-01, 6.909e-02, 6.828e-03, -2.225e-02, 8.952e-03, -1.105e-03),
    9: (-7.175, 3.241e-01, -3.337e-01, 1.834e-01, -6.513e-02, 1.433e-02, -1.731e-03, 8.645e-05),
    10: (0.0, -7.699e-02, -4.928e-02, 4.321e-02, -1.258e-02, 1.807e-03, -1.275e-04, 3.433e-06),
    11: (-6.465, -8.796e-02, 3.043e-02, -9.774e-03, 2.054e-03, -2.336e-04, 1.158e-05, -9.435e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9823439B2/example-7")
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
