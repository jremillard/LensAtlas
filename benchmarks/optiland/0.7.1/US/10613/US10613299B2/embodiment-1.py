"""US10613299B2/embodiment-1: miniature camera lens, 6 elements, 3.805 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.805 / 2.1
HALF_FIELD = 38.215

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.05, None),  # 1: stop
    (2.563, 0.24, (1.7174, 29.5)),
    (1.877, 0.048, None),
    (1.816, 0.618, (1.5445, 55.99)),
    (-7.971, 0.67, None),  # 5
    (-5.87, 0.471, (1.651, 21.51)),
    (12.35, 0.183, None),
    (-2.496, 0.457, (1.5352, 56.09)),
    (-1.715, 0.035, None),
    (5.869, 0.64, (1.713, 53.94)),  # 10
    (-4.469, 0.672, None),
    (-1.76, 0.24, (1.5352, 56.09)),
    (5.186, 0.198, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-9.4519, -2.874e-03, -3.3001e-02, -3.4028e-02, 4.4825e-02, 2.9241e-02, -8.8901e-02, 4.6695e-02),
    3: (-4.5809, 8.1537e-03, -3.1276e-02, -6.9568e-02, 1.0761e-01, -3.9288e-02, -3.2191e-02, 2.5801e-02),
    4: (-2.6526, 5.4795e-02, -2.1886e-03, -3.0417e-02, 4.0619e-02, -7.8849e-03, -7.6315e-03, 1.8697e-03),
    5: (0.0, -2.9942e-02, 3.0209e-03, 2.9167e-02, -3.8322e-02, 3.3077e-02, -1.7537e-02, 1.7208e-03),
    6: (0.0, -1.7218e-01, 1.3952e-02, 4.4466e-02, -7.8978e-02, 8.527e-03, 6.7044e-02, -4.148e-02),
    7: (0.0, -1.3663e-01, 4.7887e-02, -1.3337e-02, 3.7207e-03, 2.6525e-03, -1.3895e-03, 3.2324e-04),
    8: (1.842, 5.3736e-02, -1.6046e-02, 1.7763e-02, 1.4048e-03, -1.7714e-03, -1.9196e-04, 3.7853e-04),
    9: (-3.1536, -4.1171e-02, 1.1126e-02, 5.7844e-03, -1.4136e-03, -1.1411e-04, 2.8284e-04, -5.1467e-05),
    10: (0.0, -2.0515e-02, 3.0804e-03, 3.9185e-04, -2.2352e-04, -3.0924e-05, 6.518e-06, -6.0869e-07),
    11: (0.0, 7.9822e-03, 2.9117e-03, 4.5108e-04, -1.2629e-04, -4.5253e-05, -2.0462e-06, 1.6423e-06),
    12: (-3.3266, -3.2521e-02, 5.0226e-03, 6.1246e-04, -7.3313e-05, -1.014e-05, -8.5314e-07, 5.9809e-07),
    13: (0.98744, -2.9037e-02, 2.4421e-03, -1.9302e-05, -1.7339e-05, -2.4496e-06, 5.3911e-08, 3.4356e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10613299B2/embodiment-1")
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
