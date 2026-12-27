"""US9958653B2/example-20: camera lens, 13 elements, 14.43 mm, f/1.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 14.43 / 1.29
HALF_FIELD = 41.42

ROWS = [  # radius, thickness, (index, Abbe number)
    (45.021, 1.5, (1.48749, 70.23)),  # 1
    (17.089, 4.0, None),
    (25.009, 1.5, (1.497, 81.61)),
    (14.482, 3.93, None),
    (36.203, 1.5, (1.497, 81.61)),  # 5
    (29.038, 5.1, (2.001, 29.14)),
    (-64.681, 1.0, (1.72916, 54.68)),
    (18.777, 8.1, None),
    (-15.448, 1.2, (1.85478, 24.8)),
    (60.925, 5.6, (1.72916, 54.68)),  # 10
    (-24.189, 0.4, None),
    (161.297, 5.43, (2.001, 29.14)),
    (-30.08, 0.4, None),
    (35.296, 7.27, (1.72916, 54.68)),
    (-23.379, 1.2, (2.001, 29.14)),  # 15
    (-208.117, 1.0, None),
    (INF, 4.1, None),  # 17: stop
    (58.508, 1.2, (1.88202, 37.22)),
    (21.535, 7.87, None),
    (24.696, 7.37, (1.497, 81.61)),  # 20
    (-18.101, 2.1, None),
    (-362.491, 1.5, (1.85478, 24.8)),
    (416.627, 11.64, None),
    (INF, 2.66, (1.51633, 64.14)),
    (INF, 1.0, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 1.42673e-05, -2.24438e-07, 5.04218e-10),
    4: (0.0, 6.33957e-06, -3.06182e-07, -2.98886e-11),
    18: (0.0, -7.37564e-07, 9.60938e-08, -5.21069e-10),
    19: (0.0, 1.50414e-06, 1.34443e-07, -7.72431e-10),
    20: (0.0, -2.05785e-05, 3.65249e-08, -6.84573e-11),
    21: (0.0, 4.62016e-05, -5.24478e-08, 3.27114e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9958653B2/example-20")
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
