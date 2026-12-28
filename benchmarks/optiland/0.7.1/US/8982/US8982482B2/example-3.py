"""US8982482B2/example-3: camera lens, 6 elements, 17.7 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 17.7 / 2.89
HALF_FIELD = 34.71

ROWS = [  # radius, thickness, (index, Abbe number)
    (51.399, 1.63, (1.48749, 70.23)),  # 1
    (9.039, 2.48, None),
    (18.264, 2.28, (1.834, 37.16)),
    (-20.687, 0.69, (1.56732, 42.82)),
    (50.027, 1.84, None),  # 5
    (INF, 4.17, None),  # 6: stop
    (-10.243, 0.83, (1.75211, 25.05)),
    (86.785, 5.03, (1.72916, 54.68)),
    (-10.686, 0.31, None),
    (28.461, 3.35, (1.6935, 53.21)),  # 10
    (-104.281, 17.15, None),
    (INF, 4.05, (1.51633, 64.14)),
    (INF, 0.75, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    10: (1.326, 1.72221e-05, 5.40432e-11, 2.825e-09),
    11: (-124.089, 4.96066e-05, 8.69061e-10, 4.18831e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8982482B2/example-3")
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
