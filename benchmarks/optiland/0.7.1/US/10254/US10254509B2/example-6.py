"""US10254509B2/example-6: camera lens, 15 elements, 49 mm, f/1.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 49 / 1.42
HALF_FIELD = 23.94

ROWS = [  # radius, thickness, (index, Abbe number)
    (62.403, 2.0, (1.48749, 70.23)),  # 1
    (26.375, 6.44, None),
    (69.523, 9.73, (1.9027, 31)),
    (-40.415, 1.5, (1.64769, 33.79)),
    (45.894, 9.49, None),  # 5
    (-28.902, 1.5, (1.85025, 30.05)),
    (-125.558, 0.2, None),
    (464.82, 8.41, (1.64, 60.08)),
    (-45.289, 0.2, None),
    (174.291, 9.52, (1.76802, 49.24)),  # 10
    (-47.045, 2.0, None),
    (INF, 5.07, None),  # 12: stop
    (-72.649, 9.09, (1.59522, 67.74)),
    (-29.2, 1.5, (1.85025, 30.05)),
    (-40.583, 0.2, None),  # 15
    (258.933, 1.5, (1.53071, 55.69)),
    (36.994, 7.66, None),
    (35.212, 7.52, (1.53071, 55.69)),
    (476.165, 2.0, None),
    (181.025, 3.77, (1.497, 81.61)),  # 20
    (-231.435, 0.2, None),
    (66.257, 1.5, (1.68893, 31.07)),
    (28.644, 11.34, None),
    (90.928, 5.69, (1.95375, 32.32)),
    (-110.768, 1.5, (1.71736, 29.52)),  # 25
    (-531.786, 7.39, None),
    (-45.755, 1.5, (1.68893, 31.07)),
    (-150.687, 13.06, None),
    (INF, 2.5, (1.51633, 64.14)),
    (INF, 1.0, None),  # 30
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -9.83703e-07, -7.01762e-10, 3.48327e-13),
    10: (0.0, -1.27462e-06, -2.08875e-10, 0.0),
    11: (0.0, 1.59973e-06, 4.23743e-10, -7.2546e-13),
    16: (0.0, -5.36285e-07, 4.89507e-11, 0.0),
    17: (0.0, 1.97279e-06, -2.83623e-09, 5.23346e-13),
    18: (0.0, -4.43462e-07, -2.30233e-09, 0.0),
    19: (0.0, -3.28438e-06, 2.01483e-09, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10254509B2/example-6")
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
