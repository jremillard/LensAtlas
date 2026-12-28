"""US11899278B2/example-1: telephoto lens, 13 elements, 130.95 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 130.95 / 1.85
HALF_FIELD = 9.38

ROWS = [  # radius, thickness, (index, Abbe number)
    (67.6359, 8.6799, (1.61997, 63.88)),  # 1
    (181.1834, 0.4, None),
    (54.6341, 11.4782, (1.437, 95.1)),
    (233.0436, 1.8824, None),
    (208.5222, 2.65, (1.72047, 34.71)),  # 5
    (41.4576, 0.3, None),
    (42.3083, 11.5, (1.59282, 68.63)),
    (276.9603, 0.4, None),
    (71.084, 5.5858, (1.58313, 59.38)),
    (181.156, 3.0, None),  # 10
    (122.3523, 3.1014, (1.95906, 17.47)),
    (473.0091, 1.9, (1.7725, 49.62)),
    (34.4892, 5.9178, None),
    (294.4306, 1.6, (1.72916, 54.67)),
    (94.0758, 17.088, None),  # 15
    (INF, 12.6914, None),  # 16: stop
    (79.1944, 1.25, (1.74077, 27.76)),
    (42.8515, 5.5, (1.61997, 63.88)),
    (-85.5729, 11.964, None),
    (-692.7243, 9.1465, (1.8061, 33.27)),  # 20
    (-38.95, 1.29, (1.51742, 52.15)),
    (278.8445, 5.0, None),
    (-51.8751, 1.28, (1.8919, 37.13)),
    (-292.7369, 17.8946, None),
    (INF, 2.5, (1.5168, 64.2)),  # 25
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -1.343732e-06, -3.875437e-10, -7.218747e-14, 1.266821e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11899278B2/example-1")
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
