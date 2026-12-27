"""US8896941B2/table-7: camera lens, 5 elements, 23.65 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 23.65 / 2.92
HALF_FIELD = 31.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (23.2362, 2.16, (1.6779, 54.89)),  # 1
    (8.9464, 1.0, None),
    (12.5597, 3.23, (1.883, 40.76)),
    (47.0545, 0.41, None),
    (INF, 2.9, None),  # 5
    (INF, 3.38, None),  # 6: stop
    (INF, 2.07, None),
    (-8.6712, 1.63, (1.8081, 22.76)),
    (-25.1262, 4.77, (1.755, 52.32)),
    (-11.1163, 0.33, None),  # 10
    (38.1602, 4.88, (1.59201, 67.02)),
    (-34.3949, 12.8065, None),
    (INF, 0.83, (1.51633, 64.14)),
    (INF, 7.63, None),
    (INF, 3.1, (1.51633, 64.14)),  # 15
    (INF, 0.5, None),
    (INF, 1.16, (1.51633, 64.14)),
    (INF, 0.89, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.7327, -2.0039e-04, -3.5129e-06, 2.5209e-08, -2.8849e-09),
    12: (-20.0, -3.1738e-05, 3.5586e-07, -1.6131e-09, 3.2862e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8896941B2/table-7")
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
