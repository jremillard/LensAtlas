"""US9958653B2/example-3: wide-angle lens, 12 elements, 12.37 mm, f/1.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 12.37 / 1.41
HALF_FIELD = 45.855

ROWS = [  # radius, thickness, (index, Abbe number)
    (50.0, 1.5, (1.59522, 67.74)),  # 1
    (13.648, 7.82, None),
    (92.631, 1.0, (1.497, 81.61)),
    (15.753, 4.52, None),
    (62.631, 3.78, (2.001, 29.13)),  # 5
    (-43.739, 1.0, (1.43875, 94.93)),
    (1300.324, 9.4, None),
    (-152.146, 1.2, (1.80518, 25.42)),
    (16.49, 5.57, (1.497, 81.61)),
    (-54.381, 4.05, None),  # 10
    (INF, 1.0, None),  # 11: stop
    (50.45, 4.38, (2.001, 29.13)),
    (-32.93, 0.4, None),
    (34.206, 5.53, (1.59522, 67.74)),
    (-20.364, 1.2, (1.84666, 23.78)),  # 15
    (232.456, 2.32, None),
    (107.461, 1.2, (1.72903, 54.04)),
    (18.009, 6.43, None),
    (46.207, 5.77, (1.72903, 54.04)),
    (-15.866, 0.4, None),  # 20
    (-35.028, 1.0, (1.84666, 23.78)),
    (-267.948, 11.35, None),
    (INF, 2.66, (1.51633, 64.14)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -1.36094e-05, -6.27185e-08, 0.0),
    4: (0.0, -4.47225e-05, -2.03357e-07, -4.22299e-10),
    17: (0.0, 1.20627e-05, -2.61967e-07, 8.60374e-10),
    18: (0.0, 3.74036e-05, -2.14913e-07, 0.0),
    19: (0.0, 5.78649e-06, 8.61366e-08, -2.43718e-10),
    20: (0.0, 6.44174e-05, -3.77935e-08, 5.92557e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9958653B2/example-3")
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
