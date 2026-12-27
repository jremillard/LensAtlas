"""US11733493B2/embodiment-3: miniature camera lens, 5 elements, 3.427 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.427 / 2.4
HALF_FIELD = 42.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.15, None),  # 1: stop
    (1.54, 0.498, (1.5444, 55.82)),
    (7.76, 0.172, None),
    (27.576, 0.198, (1.661, 20.53)),
    (3.908, 0.31, None),  # 5
    (13.031, 0.454, (1.5444, 55.82)),
    (38.962, 0.488, None),
    (-34.379, 0.682, (1.5346, 55.69)),
    (-1.014, 0.163, None),
    (4.437, 0.403, (1.5346, 55.69)),  # 10
    (0.739, 0.389, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.513, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.214, 3.1663e-02, 2.687e-01, -2.5783e+00, 1.4865e+01, -5.345e+01, 1.2014e+02, -1.6433e+02, 1.2487e+02, -4.0498e+01),
    3: (94.058, -7.3308e-02, 2.5478e-01, -3.7706e+00, 2.6671e+01, -1.1775e+02, 3.2076e+02, -5.2896e+02, 4.8425e+02, -1.8969e+02),
    4: (-17054.0, 2.0955e-02, -3.9567e-01, 2.4523e+00, -1.0628e+01, 3.0908e+01, -6.0834e+01, 7.7341e+01, -5.7127e+01, 1.86e+01),
    5: (-3.7054, -2.533e-02, 4.0135e-01, -1.8413e+00, 7.378e+00, -2.0269e+01, 3.6199e+01, -3.9786e+01, 2.4451e+01, -6.4111e+00),
    6: (161.5, -1.474e-01, -7.1213e-02, 7.8252e-01, -3.5834e+00, 9.4101e+00, -1.5631e+01, 1.6022e+01, -9.3233e+00, 2.377e+00),
    7: (481.39, -1.1736e-01, -4.5249e-02, 2.1987e-01, -7.13e-01, 1.3953e+00, -1.7689e+00, 1.3823e+00, -6.0515e-01, 1.1383e-01),
    8: (237.56, 3.6142e-02, -6.0342e-02, 1.3805e-02, 6.3363e-03, 4.2511e-03, -1.3352e-02, 8.0428e-03, -1.9419e-03, 1.689e-04),
    9: (-4.6297, -1.4788e-02, -2.3448e-03, -4.6745e-02, 7.4044e-02, -4.7199e-02, 1.7007e-02, -3.7252e-03, 4.6567e-04, -2.534e-05),
    10: (-173.33, -1.3392e-01, -3.8564e-02, 6.98e-02, -3.0028e-02, 6.8582e-03, -9.3738e-04, 7.6944e-05, -3.4979e-06, 6.7485e-08),
    11: (-4.5261, -1.1751e-01, 6.1754e-02, -2.5149e-02, 7.3299e-03, -1.4819e-03, 1.9681e-04, -1.6074e-05, 7.2931e-07, -1.416e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11733493B2/embodiment-3")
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
