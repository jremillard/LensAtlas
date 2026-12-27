"""US9753250B2/example-5: camera lens, 12 elements, 14.66 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 14.66 / 2.04
HALF_FIELD = 39.985

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4533.348, 0.8, (1.51633, 64.14)),  # 1
    (8.07, 6.89, None),
    (65.534, 2.32, (1.90366, 31.32)),
    (-22.083, 1.27, None),
    (-16.836, 0.51, (1.84666, 23.78)),  # 5
    (43530.778, 0.0, (1.56384, 60.67)),
    (43530.778, 1.61, (1.60738, 56.81)),
    (-111.869, 0.36, None),
    (22.373, 3.6, (1.58313, 59.38)),
    (-12.096, 0.52, None),  # 10
    (INF, 2.5, None),  # 11: stop
    (-102.66, 0.4, (1.51633, 64.14)),
    (12.65, 3.6, None),
    (20.26, 2.8, (1.58913, 61.14)),
    (-48.46, 1.02, None),  # 15
    (1349.848, 3.0, (1.883, 40.76)),
    (-10.987, 0.0, (1.56384, 60.67)),
    (-10.987, 0.5, (1.72151, 29.23)),
    (27.243, 1.83, None),
    (-376.384, 1.47, (1.7432, 49.34)),  # 20
    (-32.701, 9.18, None),
    (INF, 0.65, (1.51633, 64.14)),
    (INF, 0.85, None),
    (INF, 1.9, (1.5231, 54.49)),
    (INF, 0.76, (1.513, 64.12)),  # 25
    (INF, 0.45, None),
    (INF, 0.8, (1.507, 63.38)),
    (INF, 0.75, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -7.10709e-05, -2.19061e-07, 0.0),
    10: (0.0, 5.3401e-05, 0.0, 0.0),
    20: (0.0, -1.26358e-04, -2.30931e-08, -1.03751e-08),
    21: (0.0, -5.17782e-05, -3.61816e-07, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9753250B2/example-5")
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
