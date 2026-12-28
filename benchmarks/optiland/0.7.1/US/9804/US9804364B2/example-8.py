"""US9804364B2/example-8: miniature camera lens, 6 elements, 6.492 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.492 / 2.3
HALF_FIELD = 42.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (-121.481, 1.498, (1.5438, 55.57)),  # 1
    (-10.738, 0.05, None),
    (INF, 0.02, None),  # 3: stop
    (5.787, 1.069, (1.5438, 55.57)),
    (-6.075, 0.071, None),  # 5
    (7.376, 0.5, (1.6349, 23.97)),
    (2.795, 0.822, None),
    (23.065, 0.624, (1.6349, 23.97)),
    (12.062, 0.457, None),
    (-9.734, 1.374, (1.5346, 56.16)),  # 10
    (-1.915, 0.614, None),
    (656.055, 0.98, (1.5346, 56.16)),
    (2.145, 1.0, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.525, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -5.512e-03, 4.993e-04, -1.992e-05, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 3.944e-03, -1.77e-04, 1.572e-04, 0.0, 0.0, 0.0, 0.0),
    4: (-0.4119, 6.709e-03, -1.463e-03, 2.364e-04, -8.65e-05, 0.0, 0.0, 0.0),
    5: (7.182, 1.294e-02, -7.818e-03, 2.106e-03, -2.137e-04, 0.0, 0.0, 0.0),
    6: (0.0, -9.917e-03, -3.025e-04, -1.057e-03, 5.066e-04, -5.669e-05, 0.0, 0.0),
    7: (-3.898, -3.701e-03, 5.578e-03, -2.371e-03, 5.268e-04, -4.496e-05, 0.0, 0.0),
    8: (0.0, -1.94e-02, 8.988e-04, 8.515e-04, -1.447e-04, 4.245e-06, 0.0, 0.0),
    9: (0.0, -1.611e-02, 1.714e-04, 2.262e-04, -9.236e-06, -1.041e-06, 0.0, 0.0),
    10: (0.0, 1.342e-03, -1.961e-04, -2.509e-04, 6.816e-05, -5.172e-06, 0.0, 0.0),
    11: (-3.306, -1.329e-02, 3.189e-03, -5.55e-04, 8.673e-05, -5.194e-06, -1.005e-07, 1.288e-08),
    12: (0.0, -1.186e-02, 8.617e-04, -1.559e-05, 6.579e-08, -3.94e-08, 2.195e-09, -3.268e-11),
    13: (-5.672, -9.221e-03, 9.387e-04, -7.46e-05, 3.53e-06, -9.134e-08, 9.866e-10, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9804364B2/example-8")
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
