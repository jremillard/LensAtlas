"""US9958653B2/example-14: camera lens, 12 elements, 14.43 mm, f/1.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 14.43 / 1.29
HALF_FIELD = 41.38

ROWS = [  # radius, thickness, (index, Abbe number)
    (94.461, 1.5, (1.48749, 70.23)),  # 1
    (17.06, 4.0, None),
    (24.648, 1.5, (1.497, 81.61)),
    (15.578, 2.77, None),
    (28.855, 5.84, (2.001, 29.14)),  # 5
    (-68.444, 1.01, (1.51633, 64.14)),
    (14.314, 8.87, None),
    (-19.049, 1.2, (1.85478, 24.8)),
    (21.984, 6.04, (1.72916, 54.68)),
    (-30.416, 1.4, None),  # 10
    (INF, 1.0, None),  # 11: stop
    (90.026, 5.97, (2.001, 29.14)),
    (-30.555, 0.4, None),
    (28.214, 8.26, (1.497, 81.61)),
    (-24.399, 1.2, (2.001, 29.14)),  # 15
    (-96.064, 2.1, None),
    (80.276, 1.2, (1.88202, 37.22)),
    (25.036, 7.85, None),
    (31.198, 7.41, (1.59201, 67.02)),
    (-19.644, 2.1, None),  # 20
    (-73.364, 1.5, (1.85478, 24.8)),
    (-233.212, 11.19, None),
    (INF, 2.66, (1.51633, 64.14)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 1.89045e-05, -2.89706e-07, 5.7579e-10),
    4: (0.0, 1.02371e-05, -3.76732e-07, 2.44918e-10),
    17: (0.0, 2.64635e-05, -3.91852e-08, 9.64945e-11),
    18: (0.0, 3.16821e-05, -1.05829e-08, 7.52656e-12),
    19: (0.0, -8.36939e-06, 2.75938e-08, -2.50887e-11),
    20: (0.0, 4.45445e-05, -4.44198e-08, 2.03637e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9958653B2/example-14")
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
