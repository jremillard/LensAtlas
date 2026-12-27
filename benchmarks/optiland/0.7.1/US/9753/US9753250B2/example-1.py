"""US9753250B2/example-1: camera lens, 12 elements, 28.83 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 28.83 / 2.06
HALF_FIELD = 39.82

ROWS = [  # radius, thickness, (index, Abbe number)
    (39.592, 1.5, (1.48749, 70.23)),  # 1
    (15.187, 12.17, None),
    (-18.0, 1.5, (1.72903, 54.04)),
    (-35.265, 0.15, None),
    (70.566, 5.99, (1.741, 52.64)),  # 5
    (-18.593, 0.01, (1.56384, 60.67)),
    (-18.593, 1.5, (1.7552, 27.51)),
    (-31.292, 3.26, None),
    (27086.843, 3.5, (1.59282, 68.63)),
    (-28.799, 1.0, None),  # 10
    (INF, 4.0, None),  # 11: stop
    (107.028, 1.2, (1.58313, 59.38)),
    (24.102, 8.61, None),
    (54.272, 4.9, (1.59282, 68.63)),
    (-32.908, 0.15, None),  # 15
    (53.73, 5.27, (1.816, 46.62)),
    (-34.121, 0.01, (1.56384, 60.67)),
    (-34.121, 1.5, (1.68893, 31.07)),
    (28.959, 5.78, None),
    (-32.032, 1.5, (1.51633, 64.14)),  # 20
    (-93.059, 13.01, None),
    (INF, 2.5, (1.51633, 64.14)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 8.17008e-05, -3.77791e-07, 8.21314e-10),
    4: (0.0, 9.34278e-05, -3.37945e-07, 8.47818e-10),
    12: (0.0, 2.61538e-06, -8.66244e-08, 0.0),
    13: (0.0, 6.26854e-06, -8.16297e-08, 0.0),
    20: (0.0, -1.58883e-05, 0.0, 0.0),
    21: (0.0, 5.00041e-06, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9753250B2/example-1")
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
