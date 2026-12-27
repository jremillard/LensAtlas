"""US9958653B2/example-19: camera lens, 13 elements, 14.43 mm, f/1.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 14.43 / 1.28
HALF_FIELD = 41.34

ROWS = [  # radius, thickness, (index, Abbe number)
    (45.008, 1.5, (1.48749, 70.23)),  # 1
    (17.046, 4.0, None),
    (22.438, 1.5, (1.497, 81.61)),
    (13.681, 4.48, None),
    (34.466, 4.65, (2.001, 29.14)),  # 5
    (-62.294, 1.0, (1.72916, 54.68)),
    (19.42, 6.87, None),
    (-14.34, 1.2, (1.85478, 24.8)),
    (95.953, 5.47, (1.72916, 54.68)),
    (-22.6, 0.4, None),  # 10
    (293.755, 5.06, (2.001, 29.14)),
    (-29.371, 0.4, None),
    (39.907, 7.06, (1.72916, 54.68)),
    (-24.36, 1.2, (2.001, 29.14)),
    (-106.741, 1.0, None),  # 15
    (INF, 4.1, None),  # 16: stop
    (59.258, 1.2, (1.88202, 37.22)),
    (22.886, 8.66, None),
    (33.671, 6.24, (1.497, 81.61)),
    (-22.429, 2.1, None),  # 20
    (288.426, 1.5, (1.85478, 24.8)),
    (42.487, 3.57, (1.72916, 54.68)),
    (-112.933, 11.29, None),
    (INF, 2.66, (1.51633, 64.14)),
    (INF, 1.0, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 5.55439e-05, -3.8981e-07, 7.66562e-10),
    4: (0.0, 5.4431e-05, -4.20176e-07, -3.46582e-10),
    17: (0.0, -4.4882e-06, 1.23396e-07, -3.36602e-10),
    18: (0.0, -5.47399e-07, 1.13967e-07, -2.33908e-10),
    19: (0.0, -9.41048e-06, 1.43643e-08, -5.00206e-11),
    20: (0.0, 2.60519e-05, -2.74315e-08, 5.37828e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9958653B2/example-19")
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
