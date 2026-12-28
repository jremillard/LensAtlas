"""US10353181B1/embodiment-3: miniature camera lens, 6 elements, 3.788 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.788 / 2.1
HALF_FIELD = 38.155

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (2.36, 0.245, (2.0018, 19.32)),
    (1.655, 0.055, None),
    (1.341, 0.615, (1.5445, 55.99)),
    (-35.135, 0.477, None),  # 5
    (4.185, 0.234, (1.651, 21.51)),
    (2.786, 0.46, None),
    (-1.648, 0.361, (1.6613, 20.37)),
    (-1.714, 0.031, None),
    (2.92, 0.947, (1.5352, 56.09)),  # 10
    (-2.145, 0.389, None),
    (-2.124, 0.23, (1.882, 37.22)),
    (4.144, 0.147, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-21.162, 6.0258e-02, -9.1849e-02, -4.0082e-02, 1.1546e-01, -1.6047e-02, -1.2909e-01, 8.3334e-02),
    3: (-15.809, 4.0341e-02, -1.4537e-02, -1.5065e-01, 1.2634e-01, 5.7583e-02, -1.5584e-01, 7.1855e-02),
    4: (-10.422, 1.3648e-01, 1.1611e-02, -7.8591e-02, 6.0389e-02, 2.1858e-02, -2.9636e-02, 2.9393e-03),
    5: (99.0, -4.7407e-02, 3.5286e-02, 2.1555e-02, -1.0367e-02, 3.8535e-02, -2.3572e-02, -9.416e-03),
    6: (-0.63218, -2.8859e-01, -2.9855e-02, 8.6677e-02, -6.0682e-02, 2.6559e-02, 1.1895e-01, -1.0344e-01),
    7: (-0.29874, -2.1716e-01, 3.4961e-02, -2.2312e-02, 2.1387e-02, 2.236e-02, -7.982e-03, -4.7238e-03),
    8: (0.69979, 2.3095e-01, -9.9451e-02, -5.6059e-03, -7.6013e-03, 4.7292e-03, 6.542e-03, 1.2784e-03),
    9: (-5.1336, -1.7734e-02, -1.8206e-02, -3.8275e-03, -2.7793e-03, -2.4071e-04, 1.5203e-03, 3.6007e-04),
    10: (-2.2089, -5.0774e-02, 1.266e-02, -1.9147e-03, -1.755e-04, -1.0073e-05, 1.5679e-05, -1.4069e-06),
    11: (-0.40248, 8.2286e-02, -1.4477e-02, 8.5163e-04, 3.8834e-05, -2.1039e-05, 2.3218e-07, 0.0),
    12: (-4.9106, -3.6428e-02, 4.2842e-03, 6.5874e-04, -3.0464e-05, -1.877e-05, -2.6436e-06, 6.2277e-07),
    13: (-39.329, -3.2132e-02, 4.1502e-03, -2.9054e-04, -1.3931e-05, 3.862e-06, 3.1654e-08, -3.5846e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10353181B1/embodiment-3")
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
