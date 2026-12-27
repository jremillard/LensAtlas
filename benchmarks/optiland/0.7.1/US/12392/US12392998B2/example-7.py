"""US12392998B2/example-7: wide-angle lens, 4 elements, 0.188 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.188 / 2.8
HALF_FIELD = 59.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.1, (1.5168, 64.2)),  # 1
    (INF, 0.041, (1.5229, 50.3)),
    (0.2465, 0.05, (1.63, 24)),
    (0.1028, 0.08, None),
    (0.1425, 0.064, (1.59, 31)),  # 5
    (INF, 0.102, (1.5168, 64.2)),
    (INF, 0.102, (1.5168, 64.2)),  # 7: stop
    (INF, 0.07, (1.5229, 50.3)),
    (-0.1428, 0.009, None),
    (INF, 0.1, (1.5168, 64.2)),  # 10
    (INF, 0.254, (1.5168, 64.2)),
    (INF, 0.02, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.0461324, 3.75925e+02, -1.37514e+04, 5.67395e+05, -3.42776e+07, 5.79769e+08),
    4: (-2.18853, 2.16476e+02, -1.68891e+04, 3.8122e+05, 8.71747e+05, -1.48286e+08),
    5: (-9.4232, 2.98735e+02, -4.17697e+04, 3.28692e+06, -1.67034e+08, 3.76355e+09),
    9: (0.0835618, 1.00261e+02, -5.63149e+03, 1.08499e+06, -6.72626e+07, 1.96066e+09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12392998B2/example-7")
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
