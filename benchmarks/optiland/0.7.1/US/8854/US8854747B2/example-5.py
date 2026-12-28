"""US8854747B2/example-5: camera lens, 7 elements, 21.74 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 21.74 / 2.05
HALF_FIELD = 32.14

ROWS = [  # radius, thickness, (index, Abbe number)
    (-32.349, 0.7, (1.54072, 47.2)),  # 1
    (12.824, 0.74, None),
    (14.509, 3.23, (1.83481, 42.7)),
    (-61.041, 2.34, None),
    (INF, 2.73, None),  # 5: stop
    (19.039, 4.51, (1.883, 40.8)),
    (-9.15, 0.8, (1.8, 29.8)),
    (21.457, 2.81, None),
    (-8.943, 0.8, (1.69895, 30.1)),
    (392.242, 0.25, None),  # 10
    (64.175, 5.64, (1.883, 40.8)),
    (-15.386, 0.15, None),
    (522.487, 2.31, (1.6779, 54.9)),
    (-42.132, 14.44, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (0.0, -6.04522e-05, -9.02142e-07, -6.96193e-09, -2.09444e-12, -1.97549e-13),
    14: (0.0, 2.59992e-05, -8.76082e-07, -2.47619e-09, -7.12892e-12, 1.25532e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8854747B2/example-5")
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
