"""US10073255B2/example-1: camera lens, 16 elements, 12.24 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 12.24 / 1.24
HALF_FIELD = 41.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (36.299, 2.5, (1.48749, 70.23)),  # 1
    (15.371, 6.04, None),
    (34.878, 3.0, (1.497, 81.61)),
    (11.582, 15.06, None),
    (-22.117, 1.5, (1.804, 46.57)),  # 5
    (312.545, 2.5, (1.84666, 23.78)),
    (-62.694, 0.2, None),
    (89.489, 6.5, (1.65844, 50.86)),
    (-20.41, 1.5, (1.69895, 30.13)),
    (178.097, 3.9, (1.43875, 94.93)),  # 10
    (-48.985, 1.0, None),
    (INF, 1.25, None),  # 12: stop
    (71.395, 4.31, (1.80518, 25.42)),
    (-99.001, 0.2, None),
    (57.394, 6.6, (1.497, 81.61)),  # 15
    (-56.686, 2.74, None),
    (-195.611, 5.83, (1.43875, 94.93)),
    (-23.388, 1.5, (1.6668, 33.05)),
    (-651.528, 1.96, None),
    (-67.77, 2.0, (1.8061, 40.88)),  # 20
    (-43.92, 0.2, None),
    (44.727, 7.79, (1.497, 81.61)),
    (-24.863, 2.0, None),
    (71.748, 1.87, (1.497, 81.61)),
    (100.0, 0.8, (1.71736, 29.52)),  # 25
    (18.234, 5.83, None),
    (43.45, 3.88, (1.497, 81.61)),
    (-49.551, 9.4, None),
    (INF, 4.11, (1.51633, 64.14)),
    (INF, 2.05, None),  # 30
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -8.54431e-07, 2.92406e-08, 8.71166e-12, 5.96446e-14),
    4: (-0.915, 2.984e-05, 5.87514e-08, 5.70905e-10, -3.59278e-13),
    15: (0.0, 1.16127e-06, -3.18739e-09, 2.26403e-12, 0.0),
    16: (0.0, 6.73233e-06, -3.06451e-08, 5.06806e-11, 0.0),
    20: (0.0, -8.16392e-06, -5.09021e-08, 1.56178e-10, 0.0),
    21: (0.0, 1.79292e-05, -1.71235e-08, 1.86557e-10, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10073255B2/example-1")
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
