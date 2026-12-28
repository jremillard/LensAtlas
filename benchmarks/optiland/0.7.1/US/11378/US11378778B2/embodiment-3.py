"""US11378778B2/embodiment-3: miniature camera lens, 6 elements, 3.499 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.499 / 1.84
HALF_FIELD = 40.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.275, None),  # 1: stop
    (1.587, 0.358, (1.5445, 55.99)),
    (1.765, 0.189, None),
    (1.75, 0.265, (1.6614, 20.41)),
    (1.622, 0.165, None),  # 5
    (-4.258, 0.442, (1.5445, 55.99)),
    (-1.1, 0.06, None),
    (4.049, 0.299, (1.6355, 23.97)),
    (1.732, 0.79, None),
    (-1.895, 0.5, (1.5445, 55.99)),  # 10
    (-1.397, 0.617, None),
    (1.024, 0.35, (1.5352, 56.12)),
    (0.745, 0.5, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.254, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.38979, -8.761e-03, -1.1459e-01, 2.331e-01, 1.3255e-01, -1.0259e+00, 1.2258e+00, -5.0924e-01),
    3: (-6.8712, -3.6637e-02, 3.0099e-01, -1.0926e+00, 1.686e+00, -8.9207e-01, -6.3893e-01, 5.823e-01),
    4: (-6.3819, -1.4273e-01, -2.1744e-01, -7.5067e-01, 2.7268e+00, -3.0669e+00, 1.2322e+00, 0.0),
    5: (-2.6598, -3.8803e-02, -1.4919e-01, -6.4228e-01, 2.426e+00, -3.4214e+00, 1.9864e+00, -3.3961e-01),
    6: (-90.0, 1.639e-01, -7.4996e-02, 1.2408e+00, -4.867e+00, 8.6023e+00, -7.7707e+00, 2.736e+00),
    7: (-14.799, -4.5402e-01, 1.4925e+00, -3.5349e+00, 5.374e+00, -4.0934e+00, 1.0243e+00, 1.2938e-01),
    8: (4.005, 1.3896e-01, -1.4011e+00, 3.7126e+00, -6.2252e+00, 6.2176e+00, -3.3893e+00, 7.6741e-01),
    9: (-19.645, 3.5178e-02, -3.3503e-01, 5.5248e-01, -6.3104e-01, 4.4004e-01, -1.7179e-01, 2.8345e-02),
    10: (0.048065, 3.1065e-02, -1.5274e-02, 4.9949e-02, -2.5599e-03, -2.9527e-02, 1.5881e-02, -2.4283e-03),
    11: (-3.0406, -1.9573e-01, 2.4051e-01, -2.632e-01, 2.1178e-01, -9.7218e-02, 2.3126e-02, -2.2216e-03),
    12: (-6.9587, -1.1912e-01, 3.9811e-02, -5.8373e-03, -5.6778e-04, 3.0111e-04, -3.3188e-05, 1.1352e-06),
    13: (-4.2734, -7.2243e-02, 2.4386e-02, -6.3547e-03, 1.1369e-03, -1.4277e-04, 1.1228e-05, -3.8133e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11378778B2/embodiment-3")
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
