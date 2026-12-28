"""US9229195B2/example-3: miniature camera lens, 5 elements, 2.86 mm, f/2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.86 / 2.42
HALF_FIELD = 44.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.02, None),  # 1: stop
    (5.399, 0.744, (1.544, 55.57)),
    (-1.267, 0.025, None),
    (7.953, 0.28, (1.635, 23.91)),
    (1.683, 0.558, None),  # 5
    (-1.458, 0.632, (1.544, 55.57)),
    (-0.882, 0.025, None),
    (3.054, 0.341, (1.535, 56.16)),
    (3.775, 0.069, None),
    (6.919, 0.41, (1.535, 56.16)),  # 10
    (1.258, 0.337, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.624, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -6.215e-02, -6.172e-01, 1.641e+00, -2.092e+00, 0.0, 0.0, 0.0),
    3: (-10.7, -4.916e-01, 7.376e-01, -1.37e+00, 1.833e+00, -1.176e+00, 0.0, 0.0),
    4: (0.0, -1.099e-01, -5.274e-02, 3.689e-01, -2.903e-01, 4.039e-02, 0.0, 0.0),
    5: (-9.522, 1.952e-03, 5.299e-02, -1.08e-01, 1.174e-01, -5.078e-02, -5.748e-03, 0.0),
    6: (0.251, 1.112e-01, -1.049e-01, 4.323e-01, -1.902e-01, -2.099e-01, 2.245e-01, -6.215e-02),
    7: (-4.61, -5.935e-01, 9.766e-01, -1.271e+00, 1.187e+00, -5.594e-01, 1.025e-01, 0.0),
    8: (-2.897, -2.541e-01, 1.348e-01, -3.032e-02, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -1.343e-01, 5.055e-02, -8.192e-03, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -4.736e-02, 3.213e-03, 1.583e-05, 0.0, 0.0, 0.0, 0.0),
    11: (-4.647, -1.177e-01, 7.866e-02, -4.571e-02, 1.788e-02, -4.397e-03, 5.89e-04, -3.225e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9229195B2/example-3")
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
