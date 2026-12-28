"""US12535661B2/example-5: camera lens, 8 elements, 12.8 mm, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 12.8 / 1.3
HALF_FIELD = 32.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.592, 1.0, (2.001, 29.1)),  # 1
    (35.757, 2.22, None),
    (-12.45, 0.49, (1.64769, 33.8)),
    (18.208, 1.0, None),
    (INF, -0.87, None),  # 5: stop
    (12.197, 2.94, (1.85135, 40.1)),
    (-16.387, 0.1, None),
    (118.52, 2.02, (1.72916, 54.7)),
    (-11.807, 0.49, (1.8081, 22.8)),
    (14.19, 0.47, None),  # 10
    (16.029, 0.5, (1.78472, 25.7)),
    (8.467, 4.23, (2.001, 29.1)),
    (-71.075, 4.53, None),
    (25.229, 1.1, (1.5311, 55.9)),
    (7.268, 1.06, None),  # 15
    (INF, 0.5, (1.51633, 64.1)),
    (INF, 0.45, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -1.14931e-04, 4.45417e-07, -2.36743e-08, 0.0, 0.0),
    7: (0.0, 5.95842e-05, 2.16407e-07, -1.41825e-08, 0.0, 0.0),
    14: (0.0, -6.87777e-03, 2.46251e-04, -7.49558e-06, 9.35756e-08, 0.0),
    15: (0.0, -6.38748e-03, 2.48242e-04, -7.63309e-06, 1.27959e-07, -9.02853e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12535661B2/example-5")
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
