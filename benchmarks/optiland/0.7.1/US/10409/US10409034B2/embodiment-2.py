"""US10409034B2/embodiment-2: miniature camera lens, 6 elements, 4.454 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.454 / 2.2
HALF_FIELD = 41.175

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2, None),  # 1: stop
    (1.717, 0.592, (1.5439, 55.95)),
    (10.406, 0.049, None),
    (6.212, 0.27, (1.6448, 22.44)),
    (2.883, 0.472, None),  # 5
    (-322.099, 0.536, (1.5439, 55.95)),
    (-5.958, 0.23, None),
    (-3.864, 0.42, (1.6355, 23.97)),
    (-10.204, 0.317, None),
    (3.161, 0.438, (1.713, 53.87)),  # 10
    (-58.047, 0.885, None),
    (-1.439, 0.291, (1.741, 52.64)),
    (-5.614, 0.35, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.14, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.30216, 5.942e-03, 5.4239e-04, -1.8021e-02, 3.9574e-03, -4.0783e-03, 6.7822e-03, -1.0204e-02),
    3: (44.115, -1.2427e-01, 1.1171e-01, -3.7376e-02, -4.1276e-02, 4.1196e-03, 7.3738e-03, -1.4756e-03),
    4: (24.402, -1.4102e-01, 1.8544e-01, -6.4092e-02, -3.2491e-02, 4.2226e-03, 1.2046e-02, -7.4945e-04),
    5: (4.9699, -4.3992e-02, 8.8555e-02, -4.19e-02, 1.2582e-02, -2.2432e-02, 5.3594e-02, -3.141e-02),
    6: (0.0, -7.1755e-02, -1.7502e-02, -1.3573e-02, -2.0862e-02, 2.8566e-02, -1.9795e-02, 1.5534e-02),
    7: (-35.505, -7.5147e-02, -2.7445e-02, 6.9753e-03, 6.231e-03, -1.3252e-02, 7.98e-03, -7.1281e-04),
    8: (-39.093, -1.1454e-01, 7.6532e-02, -1.5047e-02, -4.4695e-04, 2.2267e-03, -1.2932e-03, 1.7934e-04),
    9: (-12.55, -1.1752e-01, 5.8477e-02, -1.0527e-03, -2.069e-03, -3.0829e-04, 1.134e-04, -1.9682e-06),
    10: (-1.3557, -5.8912e-02, 1.1645e-03, -3.0359e-04, -9.2679e-04, 5.9259e-04, -1.9175e-04, 2.3138e-05),
    11: (0.0, 2.8786e-02, -3.0692e-02, 8.9507e-03, -1.6184e-03, 1.7792e-04, -1.4057e-05, 8.7156e-07),
    12: (-1.5619, 2.3497e-02, -1.5565e-02, 5.8204e-03, -9.9131e-04, 8.9467e-05, -4.2382e-06, 8.5864e-08),
    13: (-18.651, 3.8191e-03, -8.2431e-03, 2.6983e-03, -5.1281e-04, 5.283e-05, -2.6882e-06, 6.0303e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10409034B2/embodiment-2")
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
