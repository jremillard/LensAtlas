"""US9753250B2/example-17: wide-angle lens, 12 elements, 20.5 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 20.5 / 1.45
HALF_FIELD = 49.545

ROWS = [  # radius, thickness, (index, Abbe number)
    (60.651, 2.0, (1.48749, 70.23)),  # 1
    (29.547, 13.23, None),
    (56.652, 1.5, (1.497, 81.54)),
    (25.457, 11.44, None),
    (89.364, 1.5, (1.48749, 70.23)),  # 5
    (27.701, 12.2, None),
    (45.381, 6.72, (2.00069, 25.46)),
    (798.602, 0.38, None),
    (33.378, 1.5, (1.56732, 42.82)),
    (22.872, 12.4, None),  # 10
    (-143.899, 1.5, (1.85478, 24.8)),
    (26.755, 9.14, (1.72916, 54.68)),
    (-149.601, 0.4, None),
    (42.948, 8.7, (1.72903, 54.04)),
    (-40.061, 1.0, None),  # 15
    (INF, 4.0, None),  # 16: stop
    (301.783, 1.5, (1.58313, 59.38)),
    (27.28, 10.32, None),
    (32.922, 10.25, (1.497, 81.54)),
    (-39.399, 0.2, None),  # 20
    (1680.878, 3.48, (1.854, 40.39)),
    (-46.112, 0.37, None),
    (-133.197, 1.5, (1.59551, 39.24)),
    (25.745, 19.28, None),
    (INF, 2.5, (1.51633, 64.14)),  # 25
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -1.48852e-06, -1.48302e-10, -7.78295e-12),
    14: (0.0, -4.38811e-06, -1.43032e-09, 2.29471e-12),
    15: (0.0, 4.14389e-06, -3.51908e-09, 0.0),
    17: (0.0, 7.20975e-06, -3.28236e-08, 0.0),
    18: (0.0, 1.04325e-05, -2.88415e-08, -3.22816e-11),
    21: (0.0, -1.49416e-05, 2.5764e-09, -1.64152e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9753250B2/example-17")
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
