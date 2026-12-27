"""US9958653B2/example-17: camera lens, 13 elements, 14.43 mm, f/1.28. Optiland 0.7.1.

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
HALF_FIELD = 40.19

ROWS = [  # radius, thickness, (index, Abbe number)
    (56.666, 1.5, (1.48749, 70.23)),  # 1
    (17.381, 4.0, None),
    (26.13, 1.5, (1.497, 81.61)),
    (14.593, 5.45, None),
    (36.407, 5.7, (2.001, 29.14)),  # 5
    (-43.0, 1.07, (1.51633, 64.14)),
    (17.284, 6.73, None),
    (-16.026, 1.2, (1.85478, 24.8)),
    (31.874, 5.8, (1.72916, 54.68)),
    (-24.566, 1.4, None),  # 10
    (INF, 1.0, None),  # 11: stop
    (74.674, 5.36, (2.001, 29.14)),
    (-35.918, 0.4, None),
    (38.381, 7.78, (1.497, 81.61)),
    (-21.723, 1.2, (2.001, 29.14)),  # 15
    (-51.835, 2.1, None),
    (-876.835, 1.9, (1.497, 81.61)),
    (4834.356, 1.01, (1.88202, 37.22)),
    (34.099, 6.79, None),
    (26.746, 7.9, (1.59201, 67.02)),  # 20
    (-19.467, 2.1, None),
    (-101.033, 1.5, (1.85478, 24.8)),
    (665.463, 11.44, None),
    (INF, 2.66, (1.51633, 64.14)),
    (INF, 1.0, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 3.02491e-05, -2.96892e-07, 7.24372e-10),
    4: (0.0, 2.08903e-05, -3.62573e-07, -1.14396e-10),
    17: (0.0, 4.34401e-05, -7.16017e-08, 2.37592e-10),
    19: (0.0, 2.76916e-05, -1.05004e-08, 3.38439e-11),
    20: (0.0, -1.95186e-05, 2.00819e-08, -8.54673e-12),
    21: (0.0, 4.36333e-05, -5.29835e-08, 2.2944e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9958653B2/example-17")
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
