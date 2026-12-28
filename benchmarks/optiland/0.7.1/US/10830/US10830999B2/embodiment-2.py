"""US10830999B2/embodiment-2: miniature camera lens, 6 elements, 3.552 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.552 / 2
HALF_FIELD = 39.645

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (1.638, 0.215, (1.671, 19.243)),
    (1.23, 0.048, None),
    (1.505, 0.513, (1.545, 55.987)),
    (7.573, 0.16, None),  # 5
    (1.853, 0.247, (1.545, 55.987)),
    (2.57, 0.367, None),
    (-5.352, 0.37, (1.535, 56.093)),
    (-2.297, 0.389, None),
    (-1.027, 0.324, (1.808, 22.761)),  # 10
    (-1.239, 0.03, None),
    (2.812, 0.962, (1.8, 42.241)),
    (1.608, 0.765, None),
    (INF, 0.21, (1.517, 64.167)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.99756, -1.1033e-01, 5.4919e-02, -7.9131e-02, -3.1721e-02, 4.0048e-02, 1.1727e-01, -1.0548e-01),
    3: (-2.0607, -1.2488e-01, 2.1319e-01, -2.545e-01, -2.4864e-01, 3.4116e-01, 4.0761e-01, -4.3919e-01),
    4: (0.88296, -1.6464e-01, 1.9246e-01, -2.2233e-01, -2.0356e-01, 1.5873e-01, 4.1523e-01, -3.2579e-01),
    5: (-167.17, -1.541e-01, 1.1917e-01, -7.2086e-02, 4.2162e-02, -3.0983e-02, -1.0295e-01, 1.7409e-01),
    6: (-2.8276, -1.8258e-01, 1.2137e-02, -9.7562e-02, 1.6082e-01, 3.0722e-02, -2.6458e-01, 2.0471e-01),
    7: (-0.18385, -8.6009e-02, -1.3389e-01, -1.16e-02, 1.5706e-01, -1.0163e-01, -9.5849e-02, 9.3618e-02),
    8: (0.0, -1.2052e-01, -1.8895e-02, -8.4845e-02, -2.8886e-02, 3.9472e-02, 3.9442e-02, -1.0322e-02),
    9: (3.0879, -9.055e-02, 1.447e-02, 3.4935e-03, -2.3427e-02, 8.7528e-03, 2.1381e-02, 1.3e-02),
    10: (-4.5167, -6.8858e-02, -1.635e-02, -1.9231e-02, 1.0405e-02, 1.0794e-02, -7.8229e-03, -1.6447e-03),
    11: (-3.6434, -7.5075e-03, -2.2172e-02, 5.6992e-03, 2.4448e-03, 4.4755e-04, 2.4277e-04, -2.3639e-04),
    12: (-20.981, -1.108e-01, 1.9559e-02, 4.9873e-04, 3.577e-05, -4.3537e-05, -2.4189e-05, 4.2056e-06),
    13: (-8.9562, -4.8083e-02, 1.0083e-02, -1.7159e-03, 1.2379e-04, -7.8441e-07, -3.2965e-07, 1.0706e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10830999B2/embodiment-2")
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
