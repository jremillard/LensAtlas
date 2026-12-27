"""US12392998B2/example-4: wide-angle lens, 4 elements, 0.224 mm, f/2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.224 / 2.83
HALF_FIELD = 59.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.1, (1.5168, 64.2)),  # 1
    (INF, 0.045, (1.5229, 50.3)),
    (1.111, 0.035, (1.63, 24)),
    (0.1177, 0.13, None),
    (0.1338, 0.119, (1.5229, 50.3)),  # 5
    (INF, 0.1, (1.5168, 64.2)),
    (INF, 0.053, None),  # 7: stop
    (0.2364, 0.068, (1.5229, 50.3)),
    (INF, 0.1, (1.5168, 64.2)),
    (INF, 0.3, (1.5168, 64.2)),  # 10
    (INF, 0.02, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (42.4938, -3.46661e+01, 9.70226e+04, -1.33543e+07, 8.47604e+08, -2.5218e+10, 2.77359e+11),
    4: (-20.1555, 6.74896e+02, -8.57074e+04, 7.38633e+06, -3.82658e+08, 1.0865e+10, -1.33472e+11),
    5: (-8.656, 3.32416e+02, -4.71671e+04, 6.29776e+06, -5.92395e+08, 3.21338e+10, -7.47792e+11),
    8: (-76.4882, 2.56483e+02, -5.59008e+04, 7.1829e+06, -5.22184e+08, 1.97653e+10, -3.01523e+11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12392998B2/example-4")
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
