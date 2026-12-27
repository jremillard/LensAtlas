"""US12392998B2/example-8: wide-angle lens, 4 elements, 0.192 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.192 / 2.8
HALF_FIELD = 58.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.1, (1.5168, 64.2)),  # 1
    (INF, 0.037, (1.511, 57)),
    (0.1023, 0.102, None),
    (0.1921, 0.089, (1.59, 31)),
    (-0.2114, 0.04, (1.511, 57)),  # 5
    (INF, 0.102, (1.5168, 64.2)),
    (INF, 0.102, (1.5168, 64.2)),  # 7: stop
    (INF, 0.07, (1.511, 57)),
    (-0.1525, 0.009, None),
    (INF, 0.1, (1.5168, 64.2)),  # 10
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.02, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-1.91221, 5.30807e+01, -1.86119e+03, -6.7815e+04, 5.22275e+06, -7.90975e+07),
    4: (-7.86472, 7.69781e+01, -5.49069e+03, 9.12301e+03, 1.44189e+07, -3.17442e+08),
    5: (-14.2474, -8.94822e+01, -1.80683e+04, 4.54821e+06, -3.29958e+08, 9.43633e+09),
    9: (0.285911, 8.39157e+01, -5.66271e+03, 1.14875e+06, -7.76388e+07, 2.37854e+09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12392998B2/example-8")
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
