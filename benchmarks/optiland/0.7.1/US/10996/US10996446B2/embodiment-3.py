"""US10996446B2/embodiment-3: miniature camera lens, 6 elements, 3.355 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.355 / 2.2
HALF_FIELD = 41.11

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.05, None),  # 1: stop
    (3.051, 0.215, (1.671, 19.243)),
    (1.606, 0.047, None),
    (2.151, 0.24, (1.903, 31.005)),
    (4.424, 0.032, None),  # 5
    (2.537, 0.467, (1.545, 55.987)),
    (-29.006, 0.51, None),
    (-6.101, 0.349, (1.535, 56.093)),
    (-2.184, 0.52, None),
    (-0.781, 0.238, (1.671, 19.243)),  # 10
    (-1.108, 0.03, None),
    (2.25, 0.983, (1.883, 40.765)),
    (1.827, 0.76, None),
    (INF, 0.21, (1.517, 64.167)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.0689, -1.5988e-01, 2.1801e-01, -2.1405e-01, 1.3532e-01, 7.3407e-02, -1.0321e-01, -9.6462e-03),
    3: (-4.9905, -1.7831e-01, 2.5511e-01, -1.2907e-01, -4.0445e-01, 2.6762e-01, 8.6479e-01, -9.2697e-01),
    4: (3.8614, -1.3597e-01, 1.354e-01, -2.446e-01, -7.4386e-02, -6.3169e-02, -2.1103e-01, 3.8084e-01),
    5: (-98.251, 1.4158e-01, 4.2008e-02, 5.1197e-02, -2.8729e-01, -3.2817e-01, 2.8395e-01, 3.3254e-01),
    6: (4.1705, -8.7324e-02, 2.5282e-01, -3.0858e-01, -7.5703e-02, 1.0763e-01, 1.2108e-01, -2.2856e-01),
    7: (72.614, -8.8522e-02, -4.9827e-02, -4.7301e-02, 3.2981e-02, 7.4172e-03, 6.1916e-02, -1.6232e-01),
    8: (-43.727, -1.0912e-01, -3.7001e-02, -2.6163e-02, -1.9434e-02, 8.488e-02, 5.0192e-02, -4.6125e-02),
    9: (2.325, -4.0974e-02, 1.5059e-02, -1.851e-02, -6.0905e-03, 2.8316e-02, 3.4586e-02, -7.1309e-03),
    10: (-3.9047, -8.4931e-02, -4.9835e-04, -1.8796e-02, 7.3509e-03, 8.3201e-03, -1.5907e-03, -4.5109e-03),
    11: (-2.914, -1.6972e-02, -1.1587e-02, 7.775e-03, 3.0197e-03, 1.1324e-03, 4.9447e-04, -4.8189e-04),
    12: (-25.447, -1.0365e-01, 1.7028e-02, 6.8614e-04, 6.0782e-05, -3.0648e-05, -2.3623e-05, 3.5317e-06),
    13: (-8.5741, -5.2145e-02, 1.1808e-02, -2.0732e-03, 1.6748e-04, 8.9933e-07, -1.0362e-06, 3.1635e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10996446B2/embodiment-3")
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
