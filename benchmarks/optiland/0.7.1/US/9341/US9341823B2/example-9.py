"""US9341823B2/example-9: miniature camera lens, 5 elements, 2.921 mm, f/2.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.921 / 2.43
HALF_FIELD = 37.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.165, None),  # 1: stop
    (1.01, 0.461, (1.544, 55.57)),
    (-82.593, 0.031, None),
    (-5.66, 0.21, (1.639, 23.25)),
    (5.131, 0.329, None),  # 5
    (-5.149, 0.25, (1.535, 55.66)),
    (-7.912, 0.243, None),
    (-3.358, 0.327, (1.535, 55.66)),
    (-6.597, 0.047, None),
    (1.149, 0.526, (1.535, 55.66)),  # 10
    (0.986, 0.4, None),
    (INF, 0.175, (1.517, 64.2)),
    (INF, 0.314, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -5.363e-02, 2.613e-01, -1.77e+00, 3.979e+00, -4.181e+00, -4.355e+00, 0.0),
    3: (0.0, -1.045e-03, -1.957e+00, 1.196e+01, -4.169e+01, 6.007e+01, -2.533e+01, 0.0),
    4: (-200.2, 1.061e-01, -1.216e+00, 1.097e+01, -4.178e+01, 6.389e+01, -2.31e+01, 0.0),
    5: (62.89, 2.046e-01, 7.893e-01, -3.162e+00, 1.193e+01, -3.111e+01, 3.811e+01, 0.0),
    6: (0.0, -1.95e-01, -1.227e-01, -1.036e+01, 7.827e+01, -2.544e+02, 3.999e+02, -2.538e+02),
    7: (0.0, 2.149e-01, -2.431e+00, 3.475e+00, 5.703e+00, -2.509e+01, 3.181e+01, -1.418e+01),
    8: (0.86, 1.481e+00, -5.268e+00, 1.055e+01, -1.631e+01, 1.739e+01, -1.098e+01, 2.96e+00),
    9: (10.33, 8.1e-01, -2.042e+00, 2.374e+00, -1.753e+00, 7.904e-01, -1.816e-01, 1.241e-02),
    10: (-2.599, -6.781e-01, 4.47e-01, -1.859e-01, 9.474e-02, -4.493e-02, 1.167e-02, -1.181e-03),
    11: (-4.593, -3.599e-01, 2.813e-01, -1.979e-01, 1.106e-01, -4.088e-02, 8.23e-03, -6.694e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9341823B2/example-9")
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
