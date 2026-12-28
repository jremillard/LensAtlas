"""US8976464B2/example-3: miniature camera lens, 4 elements, 2.22 mm, f/2.2. Optiland 0.7.1.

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
HALF_FIELD = 33.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.057, None),  # 1: stop
    (1.459, 0.471, (1.5346, 56.16)),
    (-1.849, 0.057, None),
    (-7.075, 0.245, (1.6355, 23.91)),
    (2.247, 0.272, None),  # 5
    (-1.218, 0.547, (1.5346, 56.16)),
    (-0.55, 0.027, None),
    (2.105, 0.374, (1.5346, 56.16)),
    (0.6, 0.25, None),
    (INF, 0.3, (1.5168, 64.2)),  # 10
    (INF, 0.557, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -7.682e-02, -3.605e-02, -2.638e+00, 8.511e+00, -2.045e+01, 0.0, 0.0),
    3: (0.0, 6.039e-01, -5.741e+00, 1.34e+01, -1.344e+01, 0.0, 0.0, 0.0),
    4: (0.0, 7.73e-01, -7.379e+00, 1.496e+01, -7.892e+00, -4.153e-01, 0.0, 0.0),
    5: (0.0, 5.671e-01, -3.803e+00, 8.367e+00, -1.203e+01, 8.802e+00, 0.0, 0.0),
    6: (0.0, 7.032e-01, -8.101e-01, 4.171e+00, -1.146e+01, 9.421e+00, 0.0, 0.0),
    7: (-3.614, -4.822e-01, 1.24e+00, -1.314e+00, 2.831e+00, -2.137e+00, 0.0, 0.0),
    8: (0.0, -5.708e-01, 6.124e-01, -4.352e-01, 1.394e-01, 4.478e-02, -2.988e-02, 0.0),
    9: (-6.128, -4.01e-01, 5.405e-01, -6.86e-01, 5.965e-01, -3.325e-01, 1.019e-01, -1.235e-02),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8976464B2/example-3")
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
