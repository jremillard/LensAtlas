"""US11543631B2/embodiment-1: wide-angle lens, 5 elements, 1.955 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.955 / 2.04
HALF_FIELD = 48.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.568, None),  # 1: stop
    (2.821, 0.329, (1.6359, 23.82)),
    (2.21, 0.248, None),
    (16.331, 0.608, (1.545, 55.81)),
    (-1.392, 0.072, None),  # 5
    (-100.0, 0.23, (1.661, 20.53)),
    (3.472, 0.214, None),
    (-2.857, 0.94, (1.545, 55.81)),
    (-0.705, 0.049, None),
    (1.177, 0.429, (1.6153, 25.94)),  # 10
    (0.542, 0.5, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.411, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-21.081, 3.8077e-01, -2.8273e-01, 1.6418e-01, 5.6056e+00, -3.2425e+01, 9.1716e+01, -1.4604e+02, 1.256e+02, -4.5831e+01),
    3: (-77.837, 1.3421e+00, -3.8014e+00, 3.5506e+00, 1.7163e+02, -1.6321e+03, 7.7969e+03, -2.1647e+04, 3.3447e+04, -2.2639e+04),
    4: (85.153, 9.5353e-03, -9.421e-01, 2.6541e+01, -5.0372e+02, 5.304e+03, -3.4173e+04, 1.3399e+05, -2.9643e+05, 2.8475e+05),
    5: (0.15546, -6.7573e-01, 2.0032e+00, 8.744e+00, -1.7287e+02, 1.0355e+03, -3.547e+03, 7.4105e+03, -8.7885e+03, 4.5063e+03),
    6: (99.0, -1.1826e+00, 6.2834e+00, -4.624e+01, 2.9414e+02, -1.3312e+03, 3.7926e+03, -6.3834e+03, 5.7971e+03, -2.1886e+03),
    7: (11.858, -6.977e-01, 2.7558e+00, -1.4532e+01, 6.2096e+01, -1.8768e+02, 3.5995e+02, -4.1341e+02, 2.6063e+02, -6.965e+01),
    8: (6.273, 1.6245e-01, -3.3978e-01, 1.0313e+00, -2.572e+00, 9.9658e+00, -3.0734e+01, 4.7841e+01, -3.4725e+01, 9.5049e+00),
    9: (-1.2415, -6.2169e-02, 1.7238e+00, -8.7316e+00, 2.4265e+01, -4.2728e+01, 4.8812e+01, -3.4938e+01, 1.4164e+01, -2.4626e+00),
    10: (-19.938, 1.1602e-01, -8.241e-01, 1.5866e+00, -1.9346e+00, 1.5442e+00, -7.8064e-01, 2.2314e-01, -2.7624e-02, 2.8427e-04),
    11: (-3.801, -1.9758e-01, 1.3056e-01, -6.0779e-02, 9.2404e-03, 9.3109e-03, -7.8457e-03, 2.7673e-03, -4.8378e-04, 3.4128e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11543631B2/embodiment-1")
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
