"""US9341823B2/example-4: miniature camera lens, 5 elements, 2.924 mm, f/2.46. Optiland 0.7.1.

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
HALF_FIELD = 37.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.165, None),  # 1: stop
    (0.995, 0.436, (1.544, 55.57)),
    (41.133, 0.046, None),
    (-6.09, 0.21, (1.639, 23.25)),
    (4.868, 0.297, None),  # 5
    (-22.161, 0.25, (1.535, 55.66)),
    (97.647, 0.26, None),
    (-2.347, 0.305, (1.639, 23.25)),
    (-3.103, 0.067, None),
    (1.167, 0.54, (1.535, 55.66)),  # 10
    (0.966, 0.4, None),
    (INF, 0.175, (1.517, 64.2)),
    (INF, 0.327, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -5.537e-02, 2.478e-01, -1.793e+00, 3.638e+00, -4.291e+00, -4.355e+00, 0.0),
    3: (0.0, -1.98e-02, -2.022e+00, 1.208e+01, -4.154e+01, 6.013e+01, -2.592e+01, 0.0),
    4: (-273.8, 8.902e-02, -1.174e+00, 1.112e+01, -4.127e+01, 6.352e+01, -2.292e+01, 0.0),
    5: (57.47, 1.962e-01, 8.527e-01, -3.071e+00, 1.244e+01, -3.13e+01, 3.811e+01, 0.0),
    6: (0.0, -2.985e-01, 1.223e-01, -1.066e+01, 7.831e+01, -2.544e+02, 3.999e+02, -2.538e+02),
    7: (0.0, 2.091e-01, -2.426e+00, 3.41e+00, 5.613e+00, -2.507e+01, 3.183e+01, -1.423e+01),
    8: (-16.59, 1.425e+00, -5.216e+00, 1.061e+01, -1.625e+01, 1.675e+01, -1.029e+01, 2.762e+00),
    9: (2.876, 8.654e-01, -2.054e+00, 2.376e+00, -1.755e+00, 7.901e-01, -1.797e-01, 1.276e-02),
    10: (-2.903, -6.73e-01, 4.491e-01, -1.855e-01, 9.506e-02, -4.492e-02, 1.156e-02, -1.159e-03),
    11: (-4.835, -3.501e-01, 2.793e-01, -1.994e-01, 1.109e-01, -4.08e-02, 8.228e-03, -6.693e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9341823B2/example-4")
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
