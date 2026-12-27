"""US9158098B2/example-1: camera lens, 12 elements, 4.55 mm, f/3.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 4.55 / 3.88
HALF_FIELD = 41.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (76.873, 1.0, (1.91082, 35.25)),  # 1
    (36.739, 0.15, None),
    (38.956, 2.99, (1.497, 81.54)),
    (-2000.0, 0.1, None),
    (34.3, 3.03, (1.43875, 94.93)),  # 5
    (330.559, 0.1, None),
    (28.995, 3.02, (1.43875, 94.93)),
    (141.577, 0.49, None),
    (-24.654, 0.4, (1.864, 40.58)),
    (8.06, 2.1, None),  # 10
    (-9.985, 0.45, (1.72916, 54.68)),
    (18.498, 0.53, None),
    (20.394, 1.45, (1.94595, 17.98)),
    (-39.429, 16.94, None),
    (INF, 0.66, None),  # 15: stop
    (6.685, 2.61, (1.58313, 59.46)),
    (-29.666, 0.97, None),
    (34.318, 0.84, (1.91082, 35.25)),
    (5.081, 2.86, (1.48749, 70.23)),
    (-13.096, 2.57, None),  # 20
    (93.325, 0.61, (1.497, 81.54)),
    (11.774, 2.48, None),
    (28.818, 1.56, (1.4971, 81.56)),
    (-14.158, 7.47, None),
    (INF, 1.0, (1.51633, 64.14)),  # 25
    (INF, 0.4, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 5.74403e-04, -4.41207e-06, -2.04129e-07, 5.25599e-09),
    10: (0.0, 4.10529e-04, 1.10341e-05, -5.97778e-07, 2.66856e-08),
    16: (0.0, -3.2165e-04, -1.38221e-06, -9.01321e-08, 1.1236e-09),
    17: (0.0, 2.5531e-04, -1.09852e-06, 2.8959e-08, 1.84211e-09),
    20: (0.0, -6.64184e-05, -4.11923e-06, 7.14519e-08, -1.70739e-08),
    22: (0.0, -3.35472e-05, 8.42006e-06, -7.30402e-07, 4.38207e-08),
    23: (0.0, -1.15495e-04, 3.9379e-05, -5.08278e-07, 2.2822e-08),
    24: (0.0, 1.24798e-04, 3.84628e-05, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9158098B2/example-1")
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
