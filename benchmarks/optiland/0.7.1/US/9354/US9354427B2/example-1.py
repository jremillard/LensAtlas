"""US9354427B2/example-1: miniature camera lens, 6 elements, 3.03 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.03 / 2.2
HALF_FIELD = 37.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.155, None),  # 1: stop
    (1.3421, 0.428, (1.544, 55.57)),
    (27.1744, 0.058, None),
    (7.87, 0.19, (1.635, 23.91)),
    (1.8165, 0.171, None),  # 5
    (1.8016, 0.231, (1.535, 56.16)),
    (2.6007, 0.425, None),
    (-1.9249, 0.477, (1.544, 55.57)),
    (-0.6143, 0.017, None),
    (2.7974, 0.285, (1.535, 56.16)),  # 10
    (0.7122, 0.258, None),
    (-3.4643, 0.195, (1.535, 56.16)),
    (-89.9982, 0.15, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.631, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.4059, -5.184e-02, 6.259e-02, -5.653e-01, 6.498e-01, 9.296e-01, -2.958e+00),
    3: (0.0, -3.08e-01, 1.952e+00, -7.994e+00, 1.798e+01, -2.561e+01, 1.557e+01),
    4: (0.0, -5.306e-01, 3.57e+00, -1.227e+01, 2.451e+01, -3.265e+01, 2.091e+01),
    5: (-19.01, -1.049e-01, 1.608e+00, -4.242e+00, 6.137e+00, -6.943e+00, 4.411e+00),
    6: (0.0, -4.49e-01, 4.557e-01, -5.831e-01, 1.13e+00, -8.414e-01, 0.0),
    7: (0.0, -1.814e-01, 1.438e-02, -2.13e-01, 4.676e-01, 0.0, 0.0),
    8: (0.0, 8.579e-02, 4.806e-02, -7.654e-02, -1.554e-01, 1.153e-01, 0.0),
    9: (-4.452, -2.844e-01, 3.402e-01, -1.496e-01, 1.02e-01, -6.663e-02, 7.988e-03),
    10: (0.0, -3.134e-01, 5.972e-02, 1.988e-02, -1.261e-02, 3.362e-03, -3.499e-04),
    11: (-8.959, -2.23e-01, 1.048e-01, -4.726e-02, 1.489e-02, -2.397e-03, 6.854e-05),
    12: (0.0, 4.489e-02, -2.651e-03, -4.166e-05, -3.777e-05, 0.0, 0.0),
    13: (0.0, -6.882e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9354427B2/example-1")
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
