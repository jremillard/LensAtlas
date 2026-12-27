"""US9958653B2/example-11: wide-angle lens, 14 elements, 12.22 mm, f/1.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 12.22 / 1.28
HALF_FIELD = 46.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (47.643, 1.5, (1.48749, 70.23)),  # 1
    (18.906, 6.89, None),
    (34.644, 1.5, (1.497, 81.61)),
    (14.8, 5.23, None),
    (17.187, 1.5, (1.8061, 40.92)),  # 5
    (11.161, 2.41, None),
    (23.928, 8.36, (2.001, 29.13)),
    (-30.498, 1.0, (1.54814, 45.79)),
    (17.47, 7.52, None),
    (-24.084, 1.2, (1.85478, 24.8)),  # 10
    (20.703, 5.93, (1.72, 43.69)),
    (-37.961, 0.8, None),
    (INF, 0.4, None),  # 13: stop
    (54.341, 5.44, (1.91082, 35.25)),
    (-30.412, 0.4, None),  # 15
    (39.754, 7.01, (1.497, 81.61)),
    (-19.594, 1.2, (2.001, 29.13)),
    (-38.465, 2.4, None),
    (414.161, 1.0, (1.90366, 31.32)),
    (18.0, 2.3, (1.85478, 24.8)),  # 20
    (25.94, 6.12, None),
    (33.842, 6.35, (1.6935, 53.21)),
    (-18.468, 0.4, None),
    (-276.994, 2.0, (1.8, 29.84)),
    (85.548, 11.94, None),  # 25
    (INF, 2.66, (1.51633, 64.14)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -8.57246e-05, -1.03782e-08, -1.94414e-10),
    6: (-0.692, -7.83164e-05, -1.21507e-07, 1.9634e-10),
    19: (0.0, -1.55962e-05, -6.30133e-09, 2.61539e-10),
    22: (0.0, -5.62796e-06, 9.16059e-09, 8.83497e-11),
    23: (0.0, 4.94331e-05, -6.53931e-08, 4.43411e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9958653B2/example-11")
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
