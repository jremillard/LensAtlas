"""US10698183B2/table-31: wide-angle lens, 7 elements, 5.8 mm, f/1.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.8 / 1.46
HALF_FIELD = 60.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.049, 2.439, (1.834, 37.3)),  # 1
    (3.148, 1.697, None),
    (INF, 0.625, None),  # 3: stop
    (-5.955, 1.0, (1.5168, 64.2)),
    (277.199, 3.615, (2.0509, 26.9)),  # 5
    (-11.665, -0.329, None),
    (INF, 1.536, None),
    (11.211, 5.103, (1.4971, 81.6)),
    (-7.749, 0.1, None),
    (22.395, 0.8, (1.98613, 16.5)),  # 10
    (8.832, 5.278, (1.4971, 81.6)),
    (-13.696, 1.135, None),
    (11.633, 2.5, (1.8061, 40.7)),
    (13.861, 3.555, None),
    (INF, 0.4, (1.5168, 64.2)),  # 15
    (INF, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-5.0, -7.45235e-06, -8.8653e-05, 4.60034e-06, -8.69499e-08, 4.66106e-10),
    2: (-1.0, -2.00355e-03, 2.76447e-05, -1.6857e-05, 5.5963e-06, -3.42047e-07),
    8: (0.0, -4.80544e-04, 1.18067e-05, -4.04222e-07, 1.26446e-08, -1.25242e-10),
    9: (0.0, 3.90951e-04, 6.28772e-06, -9.41114e-08, 1.22979e-09, 7.97578e-11),
    13: (0.0, -4.5096e-04, 1.33152e-05, -4.55111e-07, 4.11886e-10, 8.04234e-11),
    14: (0.0, -1.80547e-03, 5.19193e-05, -1.86995e-06, 3.72041e-08, -2.81109e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10698183B2/table-31")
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
