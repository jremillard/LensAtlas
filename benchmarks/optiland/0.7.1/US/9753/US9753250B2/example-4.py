"""US9753250B2/example-4: wide-angle lens, 9 elements, 20 mm, f/2.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 20 / 2.12
HALF_FIELD = 50.24

ROWS = [  # radius, thickness, (index, Abbe number)
    (36.966, 1.5, (1.48749, 70.23)),  # 1
    (15.651, 9.92, None),
    (104.705, 1.5, (1.497, 81.54)),
    (18.178, 10.02, None),
    (34.233, 3.11, (1.85135, 40.1)),  # 5
    (139.362, 8.13, None),
    (-49.466, 1.88, (1.76182, 26.52)),
    (64.5, 4.76, (1.72916, 54.68)),
    (-26.988, 0.15, None),
    (28.752, 3.12, (1.59282, 68.63)),  # 10
    (-233.242, 1.0, None),
    (INF, 4.0, None),  # 12: stop
    (122.104, 1.2, (1.58313, 59.38)),
    (26.218, 8.59, None),
    (43.419, 6.98, (1.59201, 67.02)),  # 15
    (-18.095, 0.15, None),
    (-54.413, 1.5, (1.68893, 31.07)),
    (42.963, 16.98, None),
    (INF, 2.5, (1.51633, 64.14)),
    (INF, 1.0, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6
    10: (0.0, -1.12227e-05, -1.25078e-08),
    13: (0.0, 7.46022e-05, -4.51838e-07),
    14: (0.0, 8.01658e-05, -3.53851e-07),
    15: (0.0, -3.48893e-05, 0.0),
    16: (0.0, 2.30001e-05, -4.45709e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9753250B2/example-4")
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
