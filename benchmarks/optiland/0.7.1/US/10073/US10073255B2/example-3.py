"""US10073255B2/example-3: camera lens, 15 elements, 17.15 mm, f/1.26. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 17.15 / 1.26
HALF_FIELD = 33.035

ROWS = [  # radius, thickness, (index, Abbe number)
    (32.026, 2.5, (1.48749, 70.23)),  # 1
    (15.89, 6.59, None),
    (49.38, 2.5, (1.497, 81.61)),
    (14.883, 3.78, None),
    (36.123, 5.5, (2.001, 29.13)),  # 5
    (-46.913, 1.27, (1.6398, 34.46)),
    (22.472, 6.1, None),
    (-17.446, 1.5, (1.673, 38.15)),
    (99.74, 3.0, (1.59349, 67)),
    (-152.014, 0.23, None),  # 10
    (-672.762, 4.69, (1.762, 40.1)),
    (-28.555, 1.0, None),
    (INF, 1.5, None),  # 13: stop
    (44.126, 8.18, (1.59282, 68.63)),
    (-44.126, 0.2, None),  # 15
    (81.931, 6.16, (1.437, 95.1)),
    (-45.479, 1.47, (1.80518, 25.42)),
    (-140.099, 0.2, None),
    (46.606, 2.5, (1.7432, 49.34)),
    (32.114, 2.48, None),  # 20
    (47.549, 8.52, (1.497, 81.61)),
    (-28.01, 1.98, None),
    (167.629, 2.05, (1.84666, 23.78)),
    (-167.629, 1.0, (1.6727, 32.1)),
    (20.452, 7.91, None),  # 25
    (30.472, 4.88, (1.59282, 68.63)),
    (-58.696, 11.14, None),
    (INF, 4.11, (1.51633, 64.14)),
    (INF, 2.05, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 1.102e-05, -2.6198e-08, 1.23579e-10),
    4: (-1.01, 3.30747e-05, -9.37804e-09, 8.11522e-11),
    19: (0.0, 1.16974e-05, -7.20617e-08, -6.2213e-11),
    20: (0.0, 3.12669e-05, -3.36762e-08, 1.97108e-11),
    21: (0.0, 5.76048e-06, 3.945e-08, 1.1164e-10),
    22: (0.0, 1.09484e-05, -2.61853e-08, 7.66353e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10073255B2/example-3")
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
