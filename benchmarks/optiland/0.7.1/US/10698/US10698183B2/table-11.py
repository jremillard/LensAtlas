"""US10698183B2/table-11: wide-angle lens, 7 elements, 5.002 mm, f/1.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.002 / 1.46
HALF_FIELD = 60.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.838, 1.912, (1.77377, 47.2)),  # 1
    (2.84, 2.778, None),
    (-5.571, 2.187, (1.90366, 31.3)),
    (-7.308, -0.351, None),
    (INF, 2.03, None),  # 5: stop
    (91.273, 4.003, (1.90366, 31.3)),
    (-14.914, 0.19, None),
    (INF, 0.589, None),
    (9.249, 4.003, (1.4971, 81.6)),
    (-9.98, 0.105, None),  # 10
    (-35.039, 0.745, (1.84666, 23.8)),
    (7.991, 3.758, (1.4971, 81.6)),
    (-11.483, -0.696, None),
    (INF, 1.122, None),
    (10.06, 3.166, (1.55332, 71.7)),  # 15
    (16.231, 3.866, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.018, -2.41654e-03, -4.19297e-06, 2.47966e-06, -8.14826e-08, 8.41214e-10),
    2: (-0.6817, -3.41489e-03, 3.30237e-05, 1.46356e-05, -1.69091e-06, 1.50548e-07),
    9: (0.0, -1.50411e-04, -6.08936e-06, 1.26111e-06, -6.35974e-08, 1.35085e-09),
    10: (0.0, 2.41967e-04, 1.34168e-05, 3.97623e-07, -3.37226e-08, 9.3253e-10),
    15: (0.0, -1.03359e-03, 1.8363e-05, -9.59413e-07, 3.60112e-08, -3.09546e-10),
    16: (0.0, -1.91771e-03, 3.87362e-05, -1.14759e-06, 3.88443e-08, -2.75049e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10698183B2/table-11")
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
