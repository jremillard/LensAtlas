"""US9804364B2/example-4: miniature camera lens, 6 elements, 6.776 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.776 / 2.45
HALF_FIELD = 41.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (-280.675, 1.373, (1.5438, 55.57)),  # 1
    (-11.717, 0.231, None),
    (INF, 0.113, None),  # 3: stop
    (11.876, 1.086, (1.5438, 55.57)),
    (-4.375, 0.04, None),  # 5
    (7.551, 0.6, (1.6142, 25.58)),
    (3.349, 1.164, None),
    (-5.264, 0.7, (1.6142, 25.58)),
    (25.631, 0.118, None),
    (27.285, 1.88, (1.5346, 56.16)),  # 10
    (-1.915, 0.705, None),
    (20.516, 0.95, (1.5346, 56.16)),
    (2.097, 1.3, None),
    (INF, 0.3, (1.567, 37.8)),
    (INF, 0.26, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -4.83e-03, 2.318e-04, -5.473e-06, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 2.692e-03, -8.471e-05, 9.967e-05, 0.0, 0.0, 0.0, 0.0),
    4: (0.69, 6.666e-03, -1.511e-03, 3.054e-04, -1.955e-04, 0.0, 0.0, 0.0),
    5: (3.341, 1.598e-02, -7.374e-03, 1.836e-03, -2.417e-04, 0.0, 0.0, 0.0),
    6: (0.0, -1.245e-02, -3.02e-04, -1.349e-03, 4.384e-04, -4.986e-05, 0.0, 0.0),
    7: (-4.982, -1.017e-02, 4.467e-03, -2.378e-03, 4.997e-04, -5.187e-05, 0.0, 0.0),
    8: (0.0, -1.718e-02, -8.549e-04, 8.395e-04, -1.324e-04, 3.13e-06, 0.0, 0.0),
    9: (0.0, -1.944e-02, 2.333e-04, 5.726e-05, -8.707e-06, 3.186e-06, 0.0, 0.0),
    10: (0.0, -9.262e-03, 2.314e-04, -1.765e-04, 5.809e-05, -4.349e-06, 0.0, 0.0),
    11: (-2.999, -1.446e-02, 3.133e-03, -5.899e-04, 8.688e-05, -4.779e-06, -7.517e-08, 9.253e-09),
    12: (0.0, -1.116e-02, 8.14e-04, -1.782e-05, 3.679e-08, -3.628e-08, 2.337e-09, -3.692e-11),
    13: (-4.621, -9.26e-03, 9.985e-04, -7.686e-05, 3.571e-06, -8.915e-08, 8.99e-10, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9804364B2/example-4")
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
