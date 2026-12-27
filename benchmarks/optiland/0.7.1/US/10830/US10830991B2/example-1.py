"""US10830991B2/example-1: wide-angle lens, 16 elements, 10.2 mm, f/1.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 10.2 / 1.42
HALF_FIELD = 49.47

ROWS = [  # radius, thickness, (index, Abbe number)
    (42.908, 2.0, (1.72916, 54.68)),  # 1
    (20.321, 4.58, None),
    (28.0, 2.0, (1.6935, 53.21)),
    (10.885, 5.0, None),
    (18.379, 5.54, (1.84666, 23.78)),  # 5
    (74.991, 1.5, (2.001, 29.14)),
    (17.663, 5.93, None),
    (-18.5, 1.5, (1.497, 81.61)),
    (-266.02, 7.1, (1.834, 37.16)),
    (-31.031, 3.17, None),  # 10
    (56.548, 6.58, (1.72916, 54.68)),
    (-31.211, 1.5, (1.69895, 30.13)),
    (22.754, 4.0, (1.43875, 94.93)),
    (182.833, 0.4, None),
    (25.179, 4.98, (1.80518, 25.42)),  # 15
    (1424.62, 1.2, None),
    (INF, 1.2, None),  # 17: stop
    (43.741, 4.66, (1.43875, 94.93)),
    (-35.941, 0.4, None),
    (-78.587, 4.26, (1.43875, 94.93)),  # 20
    (-16.468, 1.5, (1.64769, 33.79)),
    (80.038, 4.31, None),
    (-69.005, 2.0, (1.88202, 37.22)),
    (-56.741, 1.79, None),
    (32.952, 7.31, (1.43875, 94.93)),  # 25
    (-16.318, 2.1, None),
    (-50.0, 2.0, (2.00069, 25.46)),
    (-60.0, 10.81, None),
    (INF, 4.0, (1.51633, 64.1)),
    (INF, 0.8, None),  # 30
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.025, 4.6783e-05, 1.90334e-08, 3.68882e-10, 0.0),
    23: (0.0, 5.61311e-05, 4.2264e-07, -4.6019e-09, 0.0),
    24: (0.0, 1.08489e-04, 5.29311e-07, -2.43622e-09, -8.44061e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10830991B2/example-1")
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
