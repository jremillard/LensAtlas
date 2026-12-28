"""US8896941B2/table-5: camera lens, 5 elements, 23.65 mm, f/2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 23.65 / 2.83
HALF_FIELD = 31.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (20.8248, 1.49, (1.6779, 54.89)),  # 1
    (8.4932, 1.33, None),
    (11.9898, 3.15, (1.883, 40.76)),
    (41.9602, 1.33, None),
    (INF, 2.32, None),  # 5
    (INF, 3.0711, None),  # 6: stop
    (INF, 1.66, None),
    (-8.5583, 1.49, (1.8081, 22.76)),
    (-25.0429, 4.4, (1.755, 52.32)),
    (-10.8285, 0.33, None),  # 10
    (41.5491, 4.48, (1.58913, 61.16)),
    (-32.8459, 17.2992, None),
    (INF, 1.66, (1.51633, 64.14)),
    (INF, 2.49, None),
    (INF, 3.1, (1.51633, 64.14)),  # 15
    (INF, 0.66, None),
    (INF, 1.16, (1.51633, 64.14)),
    (INF, 0.84, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.0048, -7.7765e-05, -1.1015e-06, -1.8637e-09, -2.9666e-10),
    12: (4.2781, 4.8095e-05, 8.4234e-09, 8.5569e-12, -2.8256e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8896941B2/table-5")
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
