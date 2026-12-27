"""US9753250B2/example-11: camera lens, 10 elements, 28.55 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 28.55 / 2.07
HALF_FIELD = 39.775

ROWS = [  # radius, thickness, (index, Abbe number)
    (-71.2, 1.5, (1.618, 63.4)),  # 1
    (19.064, 7.68, None),
    (57.16, 4.11, (1.72, 46.02)),
    (-39.245, 4.53, None),
    (-25.608, 1.02, (1.72151, 29.23)),  # 5
    (-63.382, 1.2, None),
    (33.16, 6.5, (1.497, 81.54)),
    (-21.721, 1.0, None),
    (INF, 3.5, None),  # 9: stop
    (146.5, 0.8, (1.58313, 59.38)),  # 10
    (23.837, 8.64, None),
    (34.495, 6.0, (1.497, 81.54)),
    (-36.866, 0.5, None),
    (42.624, 6.0, (1.883, 40.76)),
    (-36.668, 0.01, (1.56384, 60.67)),  # 15
    (-36.668, 1.5, (1.6727, 32.1)),
    (24.456, 5.43, None),
    (-49.051, 1.7, (1.8061, 40.92)),
    (-310.884, 13.84, None),
    (INF, 2.5, (1.51633, 64.14)),  # 20
    (INF, 1.03, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -1.10828e-05, 4.72533e-09, -5.22571e-11),
    8: (0.0, 1.71078e-05, 0.0, 0.0),
    10: (0.0, -4.69699e-06, 0.0, 0.0),
    11: (0.0, -3.1667e-06, 1.80213e-08, 0.0),
    18: (0.0, -2.66136e-05, 2.09149e-08, -4.32236e-10),
    19: (0.0, 4.54112e-06, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9753250B2/example-11")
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
