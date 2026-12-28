"""US10698183B2/table-1: wide-angle lens, 7 elements, 5.084 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.084 / 1.6
HALF_FIELD = 60.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.41, 2.035, (1.77377, 47.2)),  # 1
    (2.977, 2.578, None),
    (-5.951, 2.692, (1.94595, 18)),
    (-8.304, -0.147, None),
    (INF, 0.924, None),  # 5: stop
    (-171.308, 3.213, (1.95375, 32.3)),
    (-16.528, 2.04, None),
    (INF, 0.0, None),
    (9.513, 4.003, (1.4971, 81.6)),
    (-9.384, 0.421, None),  # 10
    (-2181.88, 0.632, (1.84666, 23.8)),
    (8.197, 3.42, (1.4971, 81.6)),
    (-13.609, 0.696, None),
    (INF, 0.696, None),
    (9.497, 2.518, (1.55332, 71.7)),  # 15
    (15.535, 3.987, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.0806, -2.06833e-03, -4.36869e-06, 2.17249e-06, -6.56251e-08, 6.41029e-10),
    2: (-1.0194, -1.16774e-03, 6.15473e-05, 1.41572e-05, -1.38215e-06, 1.49751e-07),
    9: (0.0, -1.81955e-04, 1.60216e-05, -6.77504e-07, 4.61939e-08, -7.68142e-10),
    10: (0.0, 4.88626e-04, 1.68242e-05, -3.1569e-07, 2.11008e-08, 1.83136e-10),
    15: (0.0, -7.90661e-04, 2.45188e-05, -1.29056e-06, 4.19311e-08, -1.79442e-10),
    16: (0.0, -1.78618e-03, 4.00672e-05, -7.98307e-07, 6.76882e-09, 7.25306e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10698183B2/table-1")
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
