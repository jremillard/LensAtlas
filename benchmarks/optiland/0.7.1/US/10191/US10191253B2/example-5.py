"""US10191253B2/example-5: camera lens, 13 elements, 17.27 mm, f/1.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 17.27 / 1.29
HALF_FIELD = 36.325

ROWS = [  # radius, thickness, (index, Abbe number)
    (40.0, 1.5, (1.48749, 70.23)),  # 1
    (14.959, 10.01, None),
    (284.838, 1.2, (1.497, 81.61)),
    (24.501, 1.55, None),
    (30.509, 6.26, (2.00069, 25.46)),  # 5
    (-32.686, 1.3, (1.58144, 40.75)),
    (22.918, 4.8, None),
    (-27.864, 1.2, (1.85478, 24.8)),
    (25.04, 6.47, (1.6968, 55.53)),
    (-34.741, 0.2, None),  # 10
    (55.767, 5.17, (1.72916, 54.68)),
    (-35.759, 0.2, None),
    (36.555, 3.19, (1.43875, 94.93)),
    (4229.057, 0.62, None),
    (INF, 3.41, None),  # 15: stop
    (112.818, 1.2, (1.854, 40.39)),
    (25.701, 9.16, None),
    (70.785, 3.81, (1.72916, 54.68)),
    (-48.006, 0.2, None),
    (28.778, 5.11, (2.001, 29.13)),  # 20
    (-53.599, 1.2, (1.85478, 24.8)),
    (18.702, 1.95, None),
    (38.612, 2.63, (1.72916, 54.68)),
    (13210.087, 11.35, None),
    (INF, 2.66, (1.51633, 64.14)),  # 25
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -1.9827e-05, -1.62289e-08, -6.87416e-11),
    4: (0.0, -4.30732e-06, -4.24639e-08, -4.55491e-11),
    16: (0.0, -1.79188e-06, 1.11638e-10, 0.0),
    17: (0.0, 3.97297e-06, -1.99307e-10, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10191253B2/example-5")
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
