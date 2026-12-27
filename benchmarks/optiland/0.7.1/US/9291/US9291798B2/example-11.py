"""US9291798B2/example-11: wide-angle lens, 6 elements, 5.759 mm, f/2.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.759 / 2.61
HALF_FIELD = 45.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.645, 0.565, (1.5438, 55.57)),  # 1
    (18.893, 0.032, None),
    (INF, 0.514, None),  # 3: stop
    (68.525, 0.39, (1.6355, 23.91)),
    (6.299, 0.13, None),  # 5
    (9.539, 0.921, (1.5346, 56.16)),
    (-10.065, 0.762, None),
    (-2.63, 1.024, (1.5346, 56.16)),
    (-1.586, 0.03, None),
    (7.455, 0.7, (1.6355, 23.91)),  # 10
    (4.517, 0.414, None),
    (4.968, 0.934, (1.5346, 56.16)),
    (2.042, 1.0, None),
    (INF, 0.3, (1.564, 51.3)),
    (INF, 0.636, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 4.343e-05, -2.066e-03, 1.401e-03, -1.297e-03, 0.0, 0.0),
    2: (0.0, -3.91e-03, -3.476e-03, -7.714e-04, -8.181e-04, 0.0, 0.0),
    4: (0.0, -1.396e-02, -6.107e-03, 6.014e-04, -1.181e-03, 0.0, 0.0),
    5: (0.0, -9.859e-03, 1.527e-03, -9.641e-04, 6.941e-05, 0.0, 0.0),
    6: (0.0, -8.799e-03, 2.118e-03, 1.897e-04, -9.219e-05, 0.0, 0.0),
    7: (0.0, -4.773e-03, -1.361e-03, -1.95e-04, -4.487e-05, 0.0, 0.0),
    8: (0.0, 2.518e-03, 2.815e-03, 1.128e-04, -1.134e-04, 0.0, 0.0),
    9: (-2.422, -2.843e-02, 5.152e-03, -4.842e-04, 7.897e-05, -3.041e-06, 3.546e-08),
    10: (0.0, -5.843e-03, -2.899e-04, -7.986e-06, 1.285e-06, 1.488e-07, -3.481e-08),
    11: (0.0, -1.01e-02, -1.417e-04, 2.549e-05, -1.525e-06, 1.974e-08, -3.768e-10),
    12: (0.0, -1.775e-02, 5.175e-04, 5.221e-06, -3.995e-07, 7.138e-09, -2.883e-10),
    13: (-4.772, -8.886e-03, 4.875e-04, -2.013e-05, 4.873e-07, -7.89e-09, 9.866e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9291798B2/example-11")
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
