"""US9958653B2/example-4: wide-angle lens, 14 elements, 12.22 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 12.22 / 1.43
HALF_FIELD = 46.19

ROWS = [  # radius, thickness, (index, Abbe number)
    (45.098, 1.5, (1.48749, 70.23)),  # 1
    (18.539, 1.95, None),
    (21.083, 1.5, (1.72916, 54.68)),
    (14.117, 4.99, None),
    (19.014, 1.5, (1.8061, 40.92)),  # 5
    (10.725, 2.91, None),
    (25.87, 3.45, (2.001, 29.13)),
    (77.203, 0.53, None),
    (41.845, 4.43, (2.001, 29.13)),
    (-39.803, 1.0, (1.54814, 45.79)),  # 10
    (14.737, 8.27, None),
    (-25.729, 1.2, (1.85478, 24.8)),
    (22.371, 4.87, (1.72, 43.69)),
    (-30.252, 0.84, None),
    (INF, 0.4, None),  # 15: stop
    (50.721, 4.61, (1.91082, 35.25)),
    (-27.243, 0.4, None),
    (62.166, 5.01, (1.497, 81.61)),
    (-17.526, 1.2, (2.001, 29.13)),
    (-39.549, 2.4, None),  # 20
    (-637.328, 1.2, (1.7432, 49.34)),
    (36.803, 6.73, None),
    (41.788, 6.17, (1.6935, 53.21)),
    (-16.602, 0.4, None),
    (-35.183, 2.0, (1.84666, 23.78)),  # 25
    (-230.322, 11.35, None),
    (INF, 2.66, (1.51633, 64.14)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -6.79321e-05, -8.02738e-08, 0.0),
    6: (-0.56, -7.4995e-05, -3.46303e-07, 2.25935e-10),
    21: (0.0, 6.91286e-05, -2.58182e-07, 9.71591e-10),
    22: (0.0, 8.5527e-05, -1.70347e-07, 9.97225e-10),
    23: (0.0, 2.63288e-06, 7.98087e-08, 7.17631e-12),
    24: (0.0, 7.02984e-05, -4.69949e-08, 5.44468e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9958653B2/example-4")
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
