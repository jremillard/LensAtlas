"""US9753250B2/example-13: camera lens, 14 elements, 35.7 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 35.7 / 1.45
HALF_FIELD = 33.95

ROWS = [  # radius, thickness, (index, Abbe number)
    (82.758, 2.0, (1.48749, 70.23)),  # 1
    (26.475, 12.85, None),
    (-67.428, 2.0, (1.8061, 40.92)),
    (-114.676, 5.55, None),
    (111.557, 5.92, (2.00178, 19.32)),  # 5
    (-61.484, 1.5, (1.64769, 33.79)),
    (60.217, 4.84, None),
    (-70.635, 1.5, (1.85478, 24.8)),
    (71.791, 7.24, (1.72916, 54.68)),
    (-61.101, 0.2, None),  # 10
    (92.804, 8.03, (1.72916, 54.68)),
    (-54.279, 0.2, None),
    (74.086, 6.62, (1.72916, 54.68)),
    (-71.438, 1.5, (1.85478, 24.8)),
    (204.074, 2.0, None),  # 15
    (INF, 4.0, None),  # 16: stop
    (147.149, 1.5, (1.58313, 59.38)),
    (30.72, 14.35, None),
    (83.25, 6.51, (1.497, 81.61)),
    (-47.602, 0.2, None),  # 20
    (59.033, 5.11, (1.72916, 54.68)),
    (-417.245, 0.2, None),
    (40.393, 2.0, (1.54814, 45.79)),
    (23.631, 11.12, None),
    (-53.621, 1.5, (1.54814, 45.79)),  # 25
    (-250.939, 13.06, None),
    (INF, 2.5, (1.51633, 64.14)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 5.07906e-06, 9.51877e-10, 5.55452e-12),
    17: (0.0, -2.57496e-06, -5.11833e-09, 0.0),
    18: (0.0, -5.01512e-07, -6.36618e-09, -8.84629e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9753250B2/example-13")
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
