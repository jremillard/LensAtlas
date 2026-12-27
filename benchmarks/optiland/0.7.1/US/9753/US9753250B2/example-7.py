"""US9753250B2/example-7: camera lens, 11 elements, 28.17 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 28.17 / 2.04
HALF_FIELD = 38.83

ROWS = [  # radius, thickness, (index, Abbe number)
    (-135.966, 1.5, (1.691, 54.82)),  # 1
    (19.834, 4.87, None),
    (93.269, 4.94, (1.90043, 37.37)),
    (-29.66, 0.01, (1.56384, 60.67)),
    (-29.66, 1.2, (1.84666, 23.78)),  # 5
    (-137.172, 10.18, None),
    (32.241, 5.99, (1.61881, 63.85)),
    (-38.246, 1.5, None),
    (INF, 3.2, None),  # 9: stop
    (161.931, 1.1, (1.58913, 61.15)),  # 10
    (22.435, 7.13, None),
    (28.145, 6.89, (1.497, 81.54)),
    (-30.22, 0.4, None),
    (46.461, 4.4, (1.83481, 42.72)),
    (-38.227, 0.01, (1.56384, 60.67)),  # 15
    (-38.227, 1.2, (1.69895, 30.13)),
    (30.923, 5.0, None),
    (-36.664, 1.5, (1.68893, 31.16)),
    (-13749.954, 14.49, None),
    (INF, 2.5, (1.51633, 64.14)),  # 20
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -1.33754e-05, -2.04623e-08, -8.38904e-11),
    8: (0.0, -6.22098e-06, -5.89285e-09, -8.22057e-11),
    10: (0.0, -1.13449e-05, 0.0, 0.0),
    11: (0.0, -6.17002e-06, 0.0, 0.0),
    18: (0.0, -3.02421e-05, 3.56736e-08, -9.83697e-10),
    19: (0.0, 1.69697e-05, 1.68934e-08, -1.40806e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9753250B2/example-7")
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
