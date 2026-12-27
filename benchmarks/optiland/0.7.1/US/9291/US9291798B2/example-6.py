"""US9291798B2/example-6: miniature camera lens, 6 elements, 6.758 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.758 / 2.2
HALF_FIELD = 41.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.25, None),  # 1: stop
    (3.874, 1.352, (1.5438, 55.57)),
    (-11.427, 0.04, None),
    (17.916, 0.5, (1.6349, 23.97)),
    (4.274, 0.625, None),  # 5
    (22.712, 0.768, (1.5346, 56.16)),
    (-31.806, 0.476, None),
    (-3.954, 1.494, (1.5346, 56.16)),
    (-1.962, 0.053, None),
    (12.215, 0.727, (1.6349, 23.97)),  # 10
    (5.349, 0.51, None),
    (6.465, 1.058, (1.5346, 56.16)),
    (2.364, 0.7, None),
    (INF, 0.3, (1.564, 51.3)),
    (INF, 0.824, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.317e-03, -9.068e-05, -1.295e-04, -5.232e-05, 0.0, 0.0, 0.0),
    3: (0.0, 9.839e-03, -5.052e-03, -7.66e-04, 2.202e-04, 0.0, 0.0, 0.0),
    4: (0.0, -1.327e-03, 1.926e-03, -2.834e-03, 5.079e-04, 0.0, 0.0, 0.0),
    5: (0.0, -1.46e-02, 6.903e-03, -2.194e-03, 2.788e-04, 0.0, 0.0, 0.0),
    6: (0.0, -1.662e-02, 8.641e-05, -6.027e-04, 2.181e-04, 0.0, 0.0, 0.0),
    7: (0.0, -7.424e-03, -8.022e-04, -1.129e-04, 7.24e-05, 0.0, 0.0, 0.0),
    8: (0.0, 2.467e-03, 1.974e-03, -6.583e-05, -1.064e-05, 0.0, 0.0, 0.0),
    9: (-2.801, -1.104e-02, 1.66e-03, 4.54e-05, -1.187e-05, -3.618e-08, 1.493e-08, 0.0),
    10: (0.0, 6.824e-04, -6.541e-04, 3.554e-05, -3.363e-06, 1.458e-07, 0.0, 0.0),
    11: (0.0, -5.235e-03, -1.079e-04, 2.561e-06, -1.065e-07, 2.285e-08, -7.051e-10, 0.0),
    12: (0.0, -1.364e-02, 5.433e-04, 6.508e-06, -9.038e-07, 1.326e-08, 2.524e-10, -5.812e-12),
    13: (-5.272, -7.376e-03, 4.108e-04, -1.774e-05, 4.801e-07, -8.169e-09, 8.638e-11, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9291798B2/example-6")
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
