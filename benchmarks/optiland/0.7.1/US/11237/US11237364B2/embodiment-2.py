"""US11237364B2/embodiment-2: miniature camera lens, 6 elements, 3.779 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.779 / 2.4
HALF_FIELD = 39.995

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.197, None),  # 1: stop
    (1.388, 0.344, (1.5439, 55.95)),
    (1.736, 0.06, None),
    (1.511, 0.266, (1.5439, 55.95)),
    (2.183, 0.191, None),  # 5
    (-224.371, 0.402, (1.5439, 55.95)),
    (-1.728, 0.213, None),
    (-1.194, 0.293, (1.6713, 19.24)),
    (-3.321, 0.24, None),
    (-5.364, 0.628, (1.6713, 19.24)),  # 10
    (-1.97, 0.486, None),
    (3.009, 0.376, (1.6397, 23.53)),
    (1.242, 0.183, None),
    (INF, 0.11, (1.5168, 64.17)),
    (INF, 0.729, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (1.4373, -9.5693e-02, 6.2688e-02, -4.7894e-01, 3.8173e-01, -2.0813e-01, 2.667e-01, -8.2431e-01, 0.0, 0.0),
    3: (0.0, -2.185e-01, 7.192e-02, -2.558e-01, 8.3229e-02, -9.5043e-03, -3.8213e-04, -1.0794e-03, 0.0, 0.0),
    4: (0.0, -2.7595e-01, -3.9449e-02, -1.6338e-01, 2.8027e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -1.4883e-01, 7.1475e-02, -1.1086e+00, 2.2606e+00, -1.4523e+00, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -9.5459e-02, -3.7976e-01, 2.1266e+00, -8.0426e+00, 1.4003e+01, -9.1648e+00, 0.0, 0.0, 0.0),
    7: (1.0972, 9.7497e-02, -7.0007e-01, 3.5258e+00, -9.196e+00, 1.1903e+01, -6.1942e+00, 0.0, 0.0, 0.0),
    8: (0.82018, 3.4047e-01, -1.3462e+00, 5.4946e+00, -1.1334e+01, 1.1481e+01, -4.3998e+00, 0.0, 0.0, 0.0),
    9: (0.0, 2.5594e-01, -1.6483e+00, 4.3997e+00, -6.6445e+00, 5.4498e+00, -2.223e+00, 3.5221e-01, 0.0, 0.0),
    10: (0.0, 2.4312e-01, -1.4438e+00, 3.4244e+00, -7.0024e+00, 1.1611e+01, -1.3483e+01, 9.6576e+00, -3.7214e+00, 5.7967e-01),
    11: (0.5018, 1.9146e-01, -4.7723e-01, 4.6063e-01, -1.152e-01, -2.0891e-01, 2.533e-01, -1.2058e-01, 2.6498e-02, -2.1787e-03),
    12: (0.0, -2.619e-01, -1.2178e-01, 2.159e-01, -1.1776e-01, 3.492e-02, -5.8647e-03, 5.1572e-04, -2.0589e-05, 4.6965e-07),
    13: (-1.8118, -3.6768e-01, 2.3351e-01, -1.1306e-01, 3.989e-02, -9.7206e-03, 1.5503e-03, -1.5229e-04, 8.3548e-06, -1.9846e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11237364B2/embodiment-2")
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
