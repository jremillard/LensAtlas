"""US9804364B2/example-6: wide-angle lens, 6 elements, 3.449 mm, f/2.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.449 / 2.24
HALF_FIELD = 45.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (-9.08, 0.5, (1.5438, 55.57)),  # 1
    (-3.94, 0.023, None),
    (INF, 0.017, None),  # 3: stop
    (7.354, 0.585, (1.5438, 55.57)),
    (-2.843, 0.02, None),  # 5
    (2.974, 0.3, (1.6349, 23.97)),
    (1.507, 0.445, None),
    (5.286, 0.38, (1.6349, 23.97)),
    (3.746, 0.219, None),
    (-4.707, 0.95, (1.5346, 56.16)),  # 10
    (-0.984, 0.08, None),
    (3.623, 0.63, (1.5346, 56.16)),
    (0.95, 0.6, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.576, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -4.258e-02, 1.988e-02, -2.546e-03, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 3.477e-02, -2.175e-02, 2.808e-02, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 3.822e-02, -8.346e-02, 4.646e-02, -2.466e-02, 0.0, 0.0, 0.0),
    5: (5.005, 2.885e-02, -1.003e-01, 8.788e-02, -1.99e-02, 0.0, 0.0, 0.0),
    6: (0.0, -8.017e-02, -2.37e-03, -2.737e-02, 6.448e-02, -2.433e-02, 0.0, 0.0),
    7: (-3.256, -3.089e-02, 6.957e-02, -9.219e-02, 6.386e-02, -1.598e-02, 0.0, 0.0),
    8: (0.0, -9.818e-02, 1.844e-02, 4.098e-02, -2.547e-02, 4.259e-03, 0.0, 0.0),
    9: (0.0, -7.148e-02, 1.222e-02, 3.628e-03, -1.242e-03, 2.47e-05, 0.0, 0.0),
    10: (0.0, 5.431e-02, 4.661e-04, -1.361e-02, 6.836e-03, -9.821e-04, 0.0, 0.0),
    11: (-3.537, -8.332e-02, 5.415e-02, -2.359e-02, 1.027e-02, -1.633e-03, -8.706e-05, 2.771e-05),
    12: (0.0, -8.4e-02, 1.216e-02, -6.086e-04, 3.063e-05, -1.139e-05, 1.948e-06, -1.263e-07),
    13: (-4.723, -4.341e-02, 1.115e-02, -2.597e-03, 3.929e-04, -3.28e-05, 1.112e-06, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9804364B2/example-6")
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
