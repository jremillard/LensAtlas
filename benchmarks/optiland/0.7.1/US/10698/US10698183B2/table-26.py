"""US10698183B2/table-26: wide-angle lens, 7 elements, 5.8 mm, f/1.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 5.8 / 1.46
HALF_FIELD = 60.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.347, 2.641, (1.834, 37.3)),  # 1
    (2.856, 3.065, None),
    (-6.099, 0.623, (1.5168, 64.2)),
    (271.233, 2.8, (2.0509, 26.9)),
    (-10.807, -0.327, None),  # 5
    (INF, 3.702, None),  # 6: stop
    (INF, -0.45, None),
    (10.36, 3.696, (1.4971, 81.6)),
    (-10.409, 0.1, None),
    (30.509, 0.8, (1.98613, 16.5)),  # 10
    (10.406, 3.405, (1.4971, 81.6)),
    (-11.97, 2.945, None),
    (13.099, 2.5, (1.8061, 40.7)),
    (26.164, 3.555, None),
    (INF, 0.4, (1.5168, 64.2)),  # 15
    (INF, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-5.0, 6.74445e-04, -1.28478e-04, 5.10609e-06, -8.99112e-08, 6.18296e-10),
    2: (-1.0, -2.07452e-03, -1.84053e-04, 2.48768e-05, -1.15022e-06, 3.7656e-08),
    8: (0.0, -3.62987e-04, -8.25603e-06, 2.16149e-06, -1.63625e-07, 4.38518e-09),
    9: (0.0, 2.98836e-04, -4.86348e-07, 4.51737e-07, -3.74857e-08, 1.02332e-09),
    13: (0.0, -2.24343e-04, 7.92834e-06, -9.21417e-07, 2.42845e-08, -5.14834e-10),
    14: (0.0, -9.4474e-04, 3.10349e-05, -2.0679e-06, 5.09236e-08, -5.82178e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10698183B2/table-26")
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
