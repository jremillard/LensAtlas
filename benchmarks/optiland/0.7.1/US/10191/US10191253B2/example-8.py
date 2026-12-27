"""US10191253B2/example-8: camera lens, 12 elements, 14.43 mm, f/1.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 14.43 / 1.29
HALF_FIELD = 41.355

ROWS = [  # radius, thickness, (index, Abbe number)
    (45.177, 1.5, (1.48749, 70.23)),  # 1
    (17.0, 4.0, None),
    (21.613, 1.5, (1.497, 81.55)),
    (16.408, 3.71, None),
    (33.13, 4.48, (1.96883, 28)),  # 5
    (-186.862, 1.04, (1.54957, 51.13)),
    (14.44, 9.33, None),
    (-18.541, 1.2, (1.85478, 24.8)),
    (28.572, 5.84, (1.72861, 54.71)),
    (-30.117, 1.54, None),  # 10
    (286.405, 4.55, (1.99807, 29.24)),
    (-33.276, 0.43, None),
    (36.446, 3.78, (1.72662, 54.82)),
    (-2481.168, 1.4, None),
    (INF, 4.1, None),  # 15: stop
    (84.278, 1.2, (1.88202, 37.22)),
    (24.173, 8.69, None),
    (42.431, 4.89, (1.72905, 54.69)),
    (-31.908, 2.1, None),
    (-82.933, 1.5, (1.84665, 23.78)),  # 20
    (36.531, 5.54, (1.60104, 64.35)),
    (-28.145, 13.06, None),
    (INF, 2.66, (1.51633, 64.14)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 5.19654e-05, -2.8163e-07, 7.08313e-13),
    4: (0.0, 5.38337e-05, -3.12605e-07, -7.1751e-10),
    16: (0.0, -1.30471e-05, 1.96636e-07, -5.69299e-10),
    17: (0.0, -7.78499e-06, 1.8651e-07, -3.57991e-10),
    18: (0.0, -1.3405e-07, 8.63654e-09, -4.17685e-11),
    19: (0.0, 2.46242e-05, -1.08174e-08, -3.39479e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10191253B2/example-8")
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
