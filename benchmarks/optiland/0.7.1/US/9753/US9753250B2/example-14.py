"""US9753250B2/example-14: wide-angle lens, 12 elements, 23.5 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 23.5 / 1.45
HALF_FIELD = 45.645

ROWS = [  # radius, thickness, (index, Abbe number)
    (63.793, 2.0, (1.48749, 70.23)),  # 1
    (28.394, 12.31, None),
    (54.669, 1.5, (1.497, 81.54)),
    (26.749, 11.59, None),
    (178.267, 1.5, (1.51633, 64.14)),  # 5
    (38.553, 8.91, None),
    (45.656, 7.34, (2.00069, 25.46)),
    (5488.639, 0.2, None),
    (29.144, 1.5, (1.56732, 42.82)),
    (22.332, 13.88, None),  # 10
    (-133.442, 1.5, (1.85478, 24.8)),
    (24.687, 9.52, (1.72916, 54.68)),
    (-322.375, 0.2, None),
    (43.258, 8.81, (1.72903, 54.04)),
    (-43.195, 1.0, None),  # 15
    (INF, 4.0, None),  # 16: stop
    (218.632, 1.5, (1.58313, 59.38)),
    (30.962, 11.12, None),
    (40.906, 9.13, (1.72916, 54.68)),
    (-42.17, 0.2, None),  # 20
    (-84.057, 3.0, (1.854, 40.39)),
    (-44.627, 0.2, None),
    (-112.252, 1.5, (1.59551, 39.24)),
    (28.787, 22.07, None),
    (INF, 2.5, (1.51633, 64.14)),  # 25
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -2.98677e-07, -6.41601e-10, -1.47571e-12),
    14: (0.0, -3.3888e-06, -8.6021e-10, 1.09677e-12),
    15: (0.0, 3.91843e-06, -3.44779e-09, 0.0),
    17: (0.0, 5.48098e-06, -2.44321e-08, 0.0),
    18: (0.0, 8.4242e-06, -2.04555e-08, -1.28267e-11),
    21: (0.0, -1.3154e-05, 2.68849e-09, -3.59054e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9753250B2/example-14")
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
