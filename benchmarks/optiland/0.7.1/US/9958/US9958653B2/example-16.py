"""US9958653B2/example-16: camera lens, 13 elements, 14.43 mm, f/1.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 14.43 / 1.28
HALF_FIELD = 41.335

ROWS = [  # radius, thickness, (index, Abbe number)
    (54.301, 1.5, (1.48749, 70.23)),  # 1
    (17.105, 4.0, None),
    (22.655, 1.5, (1.497, 81.61)),
    (13.783, 5.65, None),
    (47.419, 4.91, (2.001, 29.14)),  # 5
    (-40.946, 1.5, (1.497, 81.61)),
    (17.739, 6.17, None),
    (-18.916, 1.2, (1.85478, 24.8)),
    (22.938, 5.88, (1.72916, 54.68)),
    (-30.236, 1.43, None),  # 10
    (INF, 1.0, None),  # 11: stop
    (86.514, 5.5, (2.001, 29.14)),
    (-30.725, 0.4, None),
    (31.726, 7.58, (1.497, 81.61)),
    (-23.755, 1.2, (2.001, 29.14)),  # 15
    (-72.101, 2.1, None),
    (58.976, 1.2, (1.88202, 37.22)),
    (23.004, 7.69, None),
    (35.206, 1.5, (1.85478, 24.8)),
    (21.523, 7.64, (1.6935, 53.21)),  # 20
    (-23.391, 2.31, None),
    (-89.135, 1.5, (1.85478, 24.8)),
    (-355.544, 10.81, None),
    (INF, 2.66, (1.51633, 64.14)),
    (INF, 1.0, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 4.11853e-05, -5.16604e-07, 1.05864e-09),
    4: (0.0, 4.3867e-05, -6.01995e-07, -1.18982e-10),
    17: (0.0, -8.15788e-06, 1.62936e-07, -2.77428e-10),
    18: (0.0, -5.38507e-06, 1.41312e-07, -6.87814e-11),
    21: (0.0, 3.31222e-05, -3.47713e-08, 4.91193e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9958653B2/example-16")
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
