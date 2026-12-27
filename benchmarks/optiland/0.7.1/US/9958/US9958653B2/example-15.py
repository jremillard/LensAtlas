"""US9958653B2/example-15: camera lens, 13 elements, 14.43 mm, f/1.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 14.43 / 1.29
HALF_FIELD = 41.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (39.248, 1.5, (1.48749, 70.23)),  # 1
    (17.0, 4.0, None),
    (24.002, 1.5, (1.497, 81.61)),
    (14.349, 4.51, None),
    (65.084, 1.5, (1.437, 95)),  # 5
    (22.522, 0.81, None),
    (25.834, 5.03, (2.001, 29.14)),
    (-61.404, 1.0, (1.51633, 64.14)),
    (15.19, 7.21, None),
    (-20.209, 1.2, (1.84666, 23.78)),  # 10
    (21.02, 5.71, (1.72916, 54.68)),
    (-33.368, 1.4, None),
    (INF, 1.0, None),  # 13: stop
    (91.934, 5.42, (2.001, 29.14)),
    (-28.949, 0.4, None),  # 15
    (28.443, 7.32, (1.497, 81.61)),
    (-24.446, 1.2, (2.001, 29.14)),
    (-100.478, 2.1, None),
    (71.73, 1.2, (1.88202, 37.22)),
    (24.866, 8.84, None),  # 20
    (33.158, 6.93, (1.59201, 67.02)),
    (-19.644, 2.1, None),
    (-127.949, 1.5, (1.84666, 23.78)),
    (494.026, 11.46, None),
    (INF, 2.66, (1.51633, 64.14)),  # 25
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 1.15247e-05, -2.93936e-07, 5.98745e-10),
    4: (0.0, 8.69902e-06, -3.66102e-07, -8.05586e-11),
    19: (0.0, 3.09849e-05, -7.67649e-08, 1.52039e-10),
    20: (0.0, 3.80996e-05, -5.06882e-08, 6.7934e-11),
    21: (0.0, -7.46752e-06, 2.20795e-08, -3.76506e-12),
    22: (0.0, 4.26645e-05, -4.46638e-08, 2.07315e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9958653B2/example-15")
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
