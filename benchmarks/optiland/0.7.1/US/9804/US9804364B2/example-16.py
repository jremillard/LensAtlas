"""US9804364B2/example-16: miniature camera lens, 6 elements, 3.408 mm, f/2.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.408 / 2.16
HALF_FIELD = 40.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.84, 0.301, (1.5348, 55.66)),  # 1
    (-39.848, 0.025, None),
    (INF, 0.06, None),  # 3: stop
    (2.811, 0.643, (1.5348, 55.66)),
    (-5.467, 0.231, None),  # 5
    (-3.109, 0.22, (1.6349, 23.97)),
    (90.98, 0.261, None),
    (17.13, 0.457, (1.5438, 55.57)),
    (-5.316, 0.187, None),
    (-1.937, 0.496, (1.6375, 23.25)),  # 10
    (-1.16, 0.045, None),
    (5.287, 0.76, (1.6142, 25.58)),
    (1.075, 0.3, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.547, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -9.323e-02, 8.517e-03, -4.25e-02, 5.241e-02, -1.307e-02, -2.711e-03, 0.0),
    2: (0.0, -4.24e-02, -3.908e-02, 4.395e-02, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 3.821e-02, -1.414e-02, -3.106e-02, 0.0, 0.0, 0.0, 0.0),
    5: (-47.27, -1.539e-01, -2.792e-02, 1.476e-01, -1.605e-01, 3.622e-02, 1.528e-02, -5.24e-04),
    6: (2.264, -2.714e-01, 3.104e-01, 7.64e-02, -2e-01, 4.064e-02, 2.39e-02, 3.27e-03),
    7: (0.0, -1.969e-01, 2.818e-01, 1.678e-02, -2.039e-01, 1.511e-01, -3.691e-02, -9.3e-04),
    8: (0.0, -4.891e-02, -1.083e-01, 1.571e-01, -1.735e-01, 5.325e-02, 2.623e-02, -1.404e-02),
    9: (7.694, -3.174e-02, 5.541e-03, -1.941e-02, -2.416e-03, -6.383e-03, 4.417e-03, -1.796e-03),
    10: (1.151, 7.054e-02, -4.921e-02, 2.925e-02, -7.971e-03, -7.906e-03, 5.456e-03, -6.134e-04),
    11: (-0.4662, 1.617e-01, -1.48e-01, 1.106e-01, -5.4e-02, 1.552e-02, -8.732e-04, 2.266e-04),
    12: (-6.929, -2.034e-01, 3.476e-02, -1.497e-02, 1.146e-02, -3.971e-03, 4.677e-04, 5.244e-05),
    13: (-5.139, -8.601e-02, 3.514e-02, -1.246e-02, 3.096e-03, -5.23e-04, 5.2e-05, -2.269e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9804364B2/example-16")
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
