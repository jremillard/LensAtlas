"""US9753250B2/example-10: camera lens, 12 elements, 27.72 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 27.72 / 2.03
HALF_FIELD = 40.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (-229.404, 1.5, (1.51633, 64.14)),  # 1
    (17.058, 10.63, None),
    (61.186, 4.5, (1.90366, 31.32)),
    (-51.235, 2.45, None),
    (-31.742, 0.98, (1.84666, 23.78)),  # 5
    (124.145, 0.01, (1.56384, 60.67)),
    (124.145, 3.12, (1.60738, 56.81)),
    (-109.204, 0.7, None),
    (32.689, 6.4, (1.58313, 59.38)),
    (-26.758, 1.0, None),  # 10
    (INF, 3.5, None),  # 11: stop
    (-108.968, 0.6, (1.51633, 64.14)),
    (21.119, 7.07, None),
    (27.361, 5.09, (1.58913, 61.14)),
    (-42.941, 1.98, None),  # 15
    (61.446, 4.38, (1.883, 40.76)),
    (-30.0, 0.01, (1.56384, 60.67)),
    (-30.0, 1.0, (1.72151, 29.23)),
    (34.461, 3.54, None),
    (-37.676, 1.5, (1.8061, 40.92)),  # 20
    (-80.455, 16.48, None),
    (INF, 2.5, (1.51633, 64.14)),
    (INF, 1.03, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -1.04649e-05, -7.31753e-09, 0.0, 0.0),
    10: (0.0, 7.07025e-06, 0.0, 0.0, 0.0),
    20: (0.0, 1.07315e-05, -1.19697e-07, 7.18235e-10, -4.44476e-12),
    21: (0.0, 3.97259e-05, -3.36777e-09, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9753250B2/example-10")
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
