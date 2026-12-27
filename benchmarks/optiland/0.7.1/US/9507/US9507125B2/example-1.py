"""US9507125B2/example-1: miniature camera lens, 7 elements, 7.51 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.51 / 2.6
HALF_FIELD = 38.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.924, 0.468, (1.5438, 55.57)),  # 1
    (7.251, 0.256, None),
    (INF, -0.06, None),  # 3: stop
    (8.01, 0.485, (1.5438, 55.57)),
    (-48.281, 0.018, None),  # 5
    (4.641, 0.422, (1.6349, 23.97)),
    (2.652, 0.353, None),
    (11.635, 0.68, (1.5438, 55.57)),
    (-7.596, 0.921, None),
    (-2.398, 1.584, (1.5438, 55.57)),  # 10
    (-2.515, 0.019, None),
    (6.401, 1.287, (1.5438, 55.57)),
    (5.113, 0.955, None),
    (-85.8141, 1.051, (1.6142, 25.58)),
    (6.9862, 0.3, None),  # 15
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.985, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -3.681e-03, -1.125e-03, -2.547e-04, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, -5.084e-03, -3.401e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 3.301e-03, -3.268e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 3.772e-03, -2.025e-03, -1.292e-03, 3.58e-04, 0.0, 0.0, 0.0),
    6: (-22.98, -6.425e-03, -9.035e-04, -3.708e-05, 1.654e-04, 0.0, 0.0, 0.0),
    7: (-6.498, -2.244e-03, 7.244e-04, 1.491e-04, -4.066e-05, 2.608e-05, -3.572e-06, 0.0),
    8: (0.0, 1.934e-03, 8.028e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 6.539e-03, 2.18e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 1.499e-02, -2.367e-05, 1.447e-04, 0.0, 0.0, 0.0, 0.0),
    11: (-0.9155, -3.441e-04, 1.65e-04, -5.051e-05, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -1.147e-02, 1.505e-04, -1.898e-05, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, -8.992e-03, -2.031e-05, 6.071e-06, -3.533e-07, 0.0, 0.0, 0.0),
    14: (0.0, -7.734e-03, 2.167e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, -1.09e-02, 4.282e-04, -5.608e-06, -2.129e-07, 5.359e-09, 1.491e-10, -4.371e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9507125B2/example-1")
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
