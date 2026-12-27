"""US9341823B2/example-1: miniature camera lens, 5 elements, 2.917 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.917 / 2.45
HALF_FIELD = 37.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.17, None),  # 1: stop
    (1.022, 0.441, (1.544, 55.57)),
    (-13.146, 0.048, None),
    (-4.287, 0.234, (1.639, 23.25)),
    (4.858, 0.284, None),  # 5
    (42.666, 0.267, (1.535, 55.66)),
    (18.737, 0.276, None),
    (-2.087, 0.301, (1.639, 23.25)),
    (-2.715, 0.06, None),
    (1.125, 0.512, (1.535, 55.66)),  # 10
    (0.916, 0.4, None),
    (INF, 0.175, (1.517, 64.17)),
    (INF, 0.314, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.06114, -6.219e-02, 2.299e-01, -1.989e+00, 3.816e+00, -4.291e+00, -4.029e+00, 0.0),
    3: (-41.01, -7.195e-04, -1.983e+00, 1.225e+01, -4.177e+01, 6.014e+01, -2.701e+01, 0.0),
    4: (-130.0, 1.036e-01, -1.063e+00, 1.113e+01, -4.128e+01, 6.352e+01, -2.433e+01, 0.0),
    5: (44.89, 2.32e-01, 7.439e-01, -2.971e+00, 1.313e+01, -3.13e+01, 3.607e+01, 0.0),
    6: (-0.1315, -3.038e-01, 5.806e-02, -1.054e+01, 7.809e+01, -2.544e+02, 4.009e+02, -2.542e+02),
    7: (-0.2006, 2.222e-01, -2.504e+00, 3.378e+00, 5.73e+00, -2.508e+01, 3.159e+01, -1.403e+01),
    8: (-19.73, 1.42e+00, -5.214e+00, 1.055e+01, -1.626e+01, 1.668e+01, -1.016e+01, 2.658e+00),
    9: (1.298, 8.958e-01, -2.087e+00, 2.367e+00, -1.743e+00, 7.859e-01, -1.805e-01, 1.389e-02),
    10: (-3.587, -6.795e-01, 4.538e-01, -1.844e-01, 9.445e-02, -4.499e-02, 1.159e-02, -1.158e-03),
    11: (-5.022, -3.469e-01, 2.757e-01, -2e-01, 1.111e-01, -4.075e-02, 8.258e-03, -6.788e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9341823B2/example-1")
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
