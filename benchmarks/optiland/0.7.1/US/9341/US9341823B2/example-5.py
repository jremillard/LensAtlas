"""US9341823B2/example-5: miniature camera lens, 5 elements, 2.924 mm, f/2.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.924 / 2.46
HALF_FIELD = 37.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.165, None),  # 1: stop
    (1.011, 0.442, (1.544, 55.57)),
    (-20.764, 0.048, None),
    (-4.32, 0.234, (1.639, 23.25)),
    (5.237, 0.28, None),  # 5
    (31.377, 0.266, (1.535, 55.66)),
    (16.307, 0.277, None),
    (-2.057, 0.289, (1.639, 23.25)),
    (-3.146, 0.059, None),
    (1.093, 0.526, (1.535, 55.66)),  # 10
    (0.959, 0.4, None),
    (INF, 0.175, (1.517, 64.17)),
    (INF, 0.314, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.04189, -5.952e-02, 2.377e-01, -1.967e+00, 3.87e+00, -4.291e+00, -4.355e+00, 0.0),
    3: (29.86, -1.13e-02, -1.99e+00, 1.229e+01, -4.197e+01, 6.014e+01, -2.592e+01, 0.0),
    4: (-120.9, 9.437e-02, -1.087e+00, 1.112e+01, -4.137e+01, 6.352e+01, -2.292e+01, 0.0),
    5: (49.1, 2.28e-01, 8.318e-01, -3.161e+00, 1.326e+01, -3.13e+01, 3.811e+01, 0.0),
    6: (-0.4616, -3.021e-01, 1.14e-01, -1.075e+01, 7.839e+01, -2.544e+02, 3.999e+02, -2.538e+02),
    7: (0.2145, 2.327e-01, -2.511e+00, 3.477e+00, 5.533e+00, -2.508e+01, 3.183e+01, -1.423e+01),
    8: (-19.64, 1.437e+00, -5.267e+00, 1.059e+01, -1.621e+01, 1.668e+01, -1.028e+01, 2.704e+00),
    9: (3.181, 8.598e-01, -2.063e+00, 2.377e+00, -1.759e+00, 7.859e-01, -1.794e-01, 1.489e-02),
    10: (-3.653, -6.75e-01, 4.518e-01, -1.851e-01, 9.483e-02, -4.499e-02, 1.158e-02, -1.159e-03),
    11: (-4.871, -3.481e-01, 2.734e-01, -1.988e-01, 1.111e-01, -4.075e-02, 8.226e-03, -6.732e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9341823B2/example-5")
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
