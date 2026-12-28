"""US8976464B2/example-1: miniature camera lens, 4 elements, 2.22 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.22 / 2.2
HALF_FIELD = 33.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.05, None),  # 1: stop
    (1.494, 0.46, (1.5346, 56.16)),
    (-1.8, 0.056, None),
    (-6.835, 0.245, (1.6355, 23.91)),
    (1.844, 0.344, None),  # 5
    (-1.174, 0.452, (1.5346, 56.16)),
    (-0.546, 0.027, None),
    (1.298, 0.355, (1.5346, 56.16)),
    (0.525, 0.25, None),
    (INF, 0.3, (1.5168, 64.2)),  # 10
    (INF, 0.603, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (2.915, -1.722e-01, -2.179e-01, -7.109e-01, -3.264e+00, 1.27e+00, 0.0, 0.0),
    3: (-46.79, 2.681e-02, -3.856e+00, 8.818e+00, -7.419e+00, 0.0, 0.0, 0.0),
    4: (0.0, 1.11e+00, -9.832e+00, 2.256e+01, -1.399e+01, -3.179e+00, 0.0, 0.0),
    5: (-21.81, 1.173e+00, -6.008e+00, 1.3e+01, -1.325e+01, 5.704e+00, 0.0, 0.0),
    6: (0.9196, 1.389e+00, -1.553e+00, 2.174e+00, -3.533e+00, 3.279e+00, 0.0, 0.0),
    7: (-4.38, -5.917e-01, 2.724e+00, -4.441e+00, 3.866e+00, -1.305e+00, 1.101e-01, 0.0),
    8: (0.0, -7.938e-01, 1.197e+00, -1.688e+00, 1.149e+00, -2.825e-01, 0.0, 0.0),
    9: (-5.69, -3.358e-01, 4.557e-01, -5.128e-01, 2.408e-01, 1.835e-02, -5.966e-02, 1.621e-02),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8976464B2/example-1")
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
