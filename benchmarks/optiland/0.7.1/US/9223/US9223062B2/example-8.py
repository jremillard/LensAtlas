"""US9223062B2/example-8: miniature camera lens, 4 elements, 2.88 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.88 / 2.04
HALF_FIELD = 38.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (1.482, 0.664, (1.5438, 55.57)),
    (-3.7, 0.03, None),
    (-5.672, 0.3, (1.6142, 25.58)),
    (3.316, 0.438, None),  # 5
    (-3.21, 0.79, (1.5346, 56.16)),
    (-0.76, 0.042, None),
    (4.049, 0.456, (1.5346, 56.16)),
    (0.693, 0.4, None),
    (INF, 0.21, (1.5168, 64.2)),  # 10
    (INF, 0.472, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.443, -9.323e-02, 9.938e-02, -7.424e-01, 1.288e+00, -1.298e+00, 0.0, 0.0),
    3: (0.0, 4.145e-01, -2.681e+00, 5.531e+00, -5.699e+00, 2.194e+00, 0.0, 0.0),
    4: (0.0, 5.052e-01, -2.932e+00, 6.109e+00, -6.255e+00, 2.679e+00, 0.0, 0.0),
    5: (-2.349, 2.376e-01, -5.38e-01, 8.28e-01, -5.005e-01, 1.407e-01, 0.0, 0.0),
    6: (5.171, 1.332e-01, -3.095e-01, 5.975e-01, -1.107e+00, 1.524e+00, -1.165e+00, 3.814e-01),
    7: (-4.155, -1.932e-01, 1.213e-01, -8.208e-02, 5.938e-02, -4.85e-02, 6.635e-02, -2.551e-02),
    8: (0.0, -3.046e-01, 9.85e-02, 6.31e-03, -8.129e-04, -3.81e-03, 1.244e-03, -1.192e-04),
    9: (-4.974, -1.577e-01, 9.657e-02, -4.791e-02, 1.579e-02, -3.248e-03, 3.556e-04, -1.434e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9223062B2/example-8")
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
