"""US10698183B2/table-21: wide-angle lens, 7 elements, 5.8 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 5.8 / 1.6
HALF_FIELD = 60.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.89, 2.842, (1.77377, 47.2)),  # 1
    (3.113, 2.749, None),
    (-6.156, 0.593, (1.51742, 52.2)),
    (32.437, 2.767, (1.95375, 32.3)),
    (-11.01, -0.256, None),  # 5
    (INF, 1.888, None),  # 6: stop
    (INF, 1.351, None),
    (9.056, 4.0, (1.55332, 71.7)),
    (-9.419, 0.101, None),
    (-45.392, 0.8, (1.75211, 25.1)),  # 10
    (8.923, 3.594, (1.55032, 75.5)),
    (-10.431, 2.569, None),
    (11.79, 2.5, (1.58313, 59.5)),
    (18.915, 3.555, None),
    (INF, 0.4, (1.5168, 64.2)),  # 15
    (INF, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-5.0, -4.97852e-04, -6.10143e-05, 3.3992e-06, -7.00278e-08, 5.46394e-10),
    2: (-1.0, -2.46736e-03, -1.05182e-04, 2.80112e-05, -1.81295e-06, 6.73457e-08),
    8: (0.0, -2.84607e-04, -1.04415e-05, 3.48782e-06, -2.76157e-07, 8.04242e-09),
    9: (0.0, 6.48133e-04, 3.42326e-06, 8.13266e-07, -7.7735e-08, 2.74876e-09),
    13: (0.0, -3.7307e-04, 1.90051e-05, -2.02388e-06, 6.90464e-08, -1.38689e-09),
    14: (0.0, -1.66424e-03, 5.52026e-05, -3.24733e-06, 9.04127e-08, -1.21105e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10698183B2/table-21")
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
