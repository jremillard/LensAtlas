"""US9958653B2/example-6: camera lens, 12 elements, 14.28 mm, f/1.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 14.28 / 1.41
HALF_FIELD = 41.755

ROWS = [  # radius, thickness, (index, Abbe number)
    (60.0, 1.5, (1.59522, 67.74)),  # 1
    (12.478, 5.84, None),
    (40.0, 1.0, (1.497, 81.61)),
    (14.998, 3.16, None),
    (35.972, 3.92, (2.001, 29.13)),  # 5
    (-42.32, 1.0, (1.43875, 94.93)),
    (414.837, 4.27, None),
    (-27.03, 1.2, (1.80518, 25.42)),
    (18.406, 5.66, (1.497, 81.61)),
    (-30.278, 1.4, None),  # 10
    (INF, 1.0, None),  # 11: stop
    (68.685, 4.59, (2.001, 29.13)),
    (-26.82, 0.4, None),
    (36.721, 5.71, (1.59522, 67.74)),
    (-19.927, 1.2, (1.84666, 23.78)),  # 15
    (694.79, 2.8, None),
    (75.396, 1.2, (1.72903, 54.04)),
    (17.574, 5.84, None),
    (41.636, 6.0, (1.72903, 54.04)),
    (-16.928, 0.4, None),  # 20
    (-32.103, 1.4, (1.84666, 23.78)),
    (-107.619, 11.35, None),
    (INF, 2.66, (1.51633, 64.14)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -2.55995e-05, -8.99603e-08, 0.0),
    4: (0.0, -5.23687e-05, -2.97602e-07, -1.85881e-10),
    17: (0.0, -4.88103e-06, -1.26125e-07, 5.63953e-10),
    18: (0.0, 1.93156e-05, -1.60732e-07, 0.0),
    19: (0.0, 1.68798e-05, 1.8607e-08, 2.04658e-11),
    20: (0.0, 5.56507e-05, -3.84768e-08, 5.5656e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9958653B2/example-6")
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
