"""US10095009B2/example-3: camera lens, 14 elements, 56.68 mm, f/3.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 56.68 / 3.56

ROWS = [  # radius, thickness, (index, Abbe number)
    (93.487, 4.3, (1.6779, 55.34)),  # 1
    (INF, 0.1, None),
    (101.8798, 1.71, (1.60342, 38.03)),
    (37.9358, 7.1, (1.497, 81.54)),
    (421.026, 13.131, None),  # 5
    (-232.265, 0.849, (1.8061, 40.92)),
    (18.5288, 2.481, (1.92286, 20.88)),
    (41.9092, 2.159, None),
    (-43.0062, 0.8, (1.883, 40.76)),
    (-2082.9947, 16.697, None),  # 10
    (INF, 1.0, None),  # 11: stop
    (32.9318, 3.2, (1.72777, 40.33)),
    (156.9787, 6.554, None),
    (72.9948, 5.75, (1.43875, 94.93)),
    (-22.9991, 0.3, None),  # 15
    (39.5181, 1.0, (1.84666, 23.78)),
    (20.3004, 6.364, None),
    (28.9403, 3.91, (1.757, 47.82)),
    (-40.7118, 0.85, (1.801, 34.97)),
    (115.5822, 14.463, None),  # 20
    (INF, 2.353, (1.92286, 18.9)),
    (-69.0045, 1.5, (1.6968, 55.53)),
    (26.9603, 6.922, None),
    (INF, 3.939, (1.48749, 70.23)),
    (-58.4259, 18.925, None),  # 25
    (INF, 0.59, (1.54763, 54.98)),
    (INF, 0.81, None),
    (INF, 1.45, (1.54763, 54.98)),
    (INF, 0.5, None),
    (INF, 0.7, (1.49784, 54.98)),  # 30
    (INF, 1.126, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    12: (0.0, -1.5647933e-05, 5.78924e-06, -3.5709865e-06, 4.1487145e-07, -1.911096e-08, -1.2738937e-09, 9.4466994e-11, -5.7099924e-12),
    13: (0.0, -1.8421397e-06, 1.6258537e-05, 5.1130288e-07, -3.2584405e-07, 4.2201496e-08, -4.0993561e-10, -3.4699955e-10, 1.4095854e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10095009B2/example-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
