"""US9958653B2/example-1: wide-angle lens, 14 elements, 12.37 mm, f/1.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 12.37 / 1.29
HALF_FIELD = 45.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (55.0, 1.5, (1.48749, 70.23)),  # 1
    (15.91, 4.92, None),
    (22.804, 1.5, (1.497, 81.61)),
    (13.911, 5.69, None),
    (46.637, 1.5, (1.7432, 49.34)),  # 5
    (18.515, 3.21, None),
    (129.872, 2.66, (2.001, 29.13)),
    (-86.634, 0.4, None),
    (33.953, 4.06, (2.001, 29.13)),
    (-103.511, 1.0, (1.54814, 45.79)),  # 10
    (18.116, 7.11, None),
    (-43.091, 1.2, (1.84666, 23.78)),
    (18.546, 6.63, (1.72, 43.69)),
    (-54.065, 1.4, None),
    (INF, 1.0, None),  # 15: stop
    (65.628, 6.75, (1.91082, 35.25)),
    (-28.862, 0.4, None),
    (39.343, 7.33, (1.497, 81.61)),
    (-20.569, 1.2, (2.001, 29.13)),
    (-53.055, 2.1, None),  # 20
    (76.582, 1.2, (1.7432, 49.34)),
    (22.423, 6.05, None),
    (44.175, 6.76, (1.61881, 63.85)),
    (-17.602, 0.4, None),
    (-52.627, 1.5, (1.80518, 25.42)),  # 25
    (-117478.336, 11.34, None),
    (INF, 2.66, (1.51633, 64.14)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -1.8437e-05, -5.06577e-08, -3.20158e-10, -1.50045e-12),
    21: (0.0, 1.32953e-05, -6.53919e-08, 3.2008e-10, 0.0),
    22: (0.0, 3.17365e-05, -6.64637e-08, 5.90911e-10, 0.0),
    24: (0.0, 4.95207e-05, -7.03512e-08, 2.17058e-10, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9958653B2/example-1")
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
