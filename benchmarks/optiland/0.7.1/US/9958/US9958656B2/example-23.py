"""US9958656B2/example-23: wide-angle lens, 15 elements, 6.15 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 6.15 / 4
HALF_FIELD = 62.115

ROWS = [  # radius, thickness, (index, Abbe number)
    (32.119, 2.0, (1.72916, 54.68)),  # 1
    (21.473, 5.55, None),
    (27.0, 2.0, (1.72916, 54.68)),
    (16.0, 5.05, None),
    (19.158, 2.0, (1.497, 81.54)),  # 5
    (8.094, 9.29, None),
    (-209.03, 1.2, (1.497, 81.61)),
    (14.558, 1.25, None),
    (17.547, 2.9, (2.00069, 25.46)),
    (30.0, 17.09, None),  # 10
    (27.294, 1.69, (1.83481, 42.71)),
    (205.914, 4.96, None),
    (INF, 2.0, None),  # 13: stop
    (18.621, 1.6, (1.74, 28.3)),
    (35.746, 0.8, (1.883, 40.8)),  # 15
    (10.775, 2.74, (1.497, 81.54)),
    (-33.141, 1.28, None),
    (-12.171, 0.8, (1.883, 40.76)),
    (47.647, 2.39, (1.497, 81.54)),
    (-19.48, 0.2, None),  # 20
    (134.532, 4.44, (1.497, 81.54)),
    (-13.417, 0.2, None),
    (57.986, 3.43, (1.43875, 94.93)),
    (-38.09, 3.5, None),
    (-58.774, 1.0, (1.72903, 54.04)),  # 25
    (-340.638, 2.15, None),
    (64.337, 3.81, (1.59201, 67.02)),
    (-47.521, 14.29, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -6.46916e-06, -7.86901e-08, 0.0),
    6: (-0.892, -1.54378e-05, -2.33394e-07, -2.23616e-09),
    7: (0.0, -1.97928e-05, 1.28669e-07, -1.04555e-09),
    26: (0.0, 3.8389e-05, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9958656B2/example-23")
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
