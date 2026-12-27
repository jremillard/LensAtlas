"""US10114200B2/example-13: wide-angle lens, 14 elements, 12.22 mm, f/1.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 12.22 / 1.41
HALF_FIELD = 46.255

ROWS = [  # radius, thickness, (index, Abbe number)
    (55.0, 1.5, (1.6935, 53.21)),  # 1
    (13.167, 6.25, None),
    (16.098, 1.5, (1.8061, 40.92)),
    (10.905, 2.73, None),
    (54.248, 3.41, (2.001, 29.13)),  # 5
    (-75.122, 0.68, None),
    (93.731, 3.44, (2.001, 29.13)),
    (-36.465, 1.0, (1.54814, 45.79)),
    (16.566, 7.86, None),
    (-19.643, 1.2, (1.85478, 24.8)),  # 10
    (879.391, 4.0, (1.72, 43.69)),
    (-21.663, 1.38, None),
    (INF, 0.4, None),  # 13: stop
    (104.934, 3.5, (1.91082, 35.25)),
    (-34.726, 0.4, None),  # 15
    (36.885, 5.93, (1.437, 95.1)),
    (-21.076, 1.2, (2.001, 29.13)),
    (-30.0, 4.4, None),
    (-46.884, 2.0, (1.8061, 40.88)),
    (-22.514, 0.4, None),  # 20
    (-44.553, 1.0, (1.80518, 25.42)),
    (21.983, 7.49, None),
    (40.051, 5.4, (1.6935, 53.21)),
    (-20.046, 0.4, None),
    (-42.305, 2.0, (1.84666, 23.78)),  # 25
    (-47.276, 11.35, None),
    (INF, 2.66, (1.51633, 64.14)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -2.15321e-04, 6.74789e-07, -2.02453e-09),
    4: (-1.199, -1.89475e-04, 7.86895e-07, -2.24144e-09),
    19: (0.0, -3.76948e-05, 2.87051e-08, 0.0),
    23: (0.0, -6.59625e-06, 3.3529e-09, 7.61971e-13),
    24: (0.0, 2.69835e-05, -3.17904e-08, 1.35926e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10114200B2/example-13")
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
