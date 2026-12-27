"""US10830991B2/example-4: camera lens, 13 elements, 16.9 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 16.9 / 1.43
HALF_FIELD = 35.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (102.262, 2.0, (1.51633, 64.14)),  # 1
    (15.444, 11.63, None),
    (-19.694, 1.5, (1.71545, 33.68)),
    (117.851, 3.59, (1.98617, 28.6)),
    (-24.191, 5.59, None),  # 5
    (-19.486, 3.35, (1.66041, 58.22)),
    (-13.479, 1.5, (1.738, 32.26)),
    (-5708.705, 3.0, (1.87667, 33.26)),
    (-44.786, 0.4, None),
    (94.919, 4.17, (1.84666, 23.78)),  # 10
    (-65.478, 1.2, None),
    (INF, 1.2, None),  # 12: stop
    (39.903, 4.34, (1.72916, 54.68)),
    (-132.248, 0.41, None),
    (32.534, 5.92, (1.72916, 54.68)),  # 15
    (-33.075, 1.5, (1.84666, 23.78)),
    (20.135, 8.91, None),
    (-576.372, 2.0, (1.88202, 37.22)),
    (208.102, 3.84, None),
    (189.054, 6.01, (1.72916, 54.68)),  # 20
    (-19.946, 2.1, None),
    (112.017, 2.0, (1.85478, 24.8)),
    (83.482, 10.65, None),
    (INF, 4.0, (1.51633, 64.1)),
    (INF, 0.8, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.926, 1.98735e-05, 2.12872e-08, 0.0),
    18: (0.0, -5.87962e-05, -3.15433e-07, 5.54064e-10),
    19: (0.0, -9.13484e-06, -2.28819e-07, 1.25592e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10830991B2/example-4")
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
