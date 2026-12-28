"""US8982482B2/example-4: camera lens, 6 elements, 17.48 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 17.48 / 2.89
HALF_FIELD = 35.115

ROWS = [  # radius, thickness, (index, Abbe number)
    (57.521, 1.16, (1.48749, 70.23)),  # 1
    (9.478, 2.57, None),
    (18.234, 2.28, (1.834, 37.16)),
    (-19.996, 0.69, (1.56732, 42.82)),
    (50.747, 1.84, None),  # 5
    (INF, 4.17, None),  # 6: stop
    (-9.562, 0.45, (1.75211, 25.05)),
    (62.35, 5.81, (1.72916, 54.68)),
    (-10.71, 0.31, None),
    (26.835, 3.2, (1.6935, 53.21)),  # 10
    (-103.176, 17.15, None),
    (INF, 4.05, (1.51633, 64.14)),
    (INF, 0.75, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    10: (1.426, 1.6848e-05, 1.47553e-07, 4.73417e-09),
    11: (-21.829, 6.47465e-05, 2.8097e-09, 8.17464e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8982482B2/example-4")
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
