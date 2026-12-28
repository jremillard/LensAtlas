"""US10613298B2/embodiment-1: miniature camera lens, 6 elements, 4.351 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.351 / 2.2
HALF_FIELD = 41.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2, None),  # 1: stop
    (1.983, 0.451, (1.713, 53.87)),
    (7.25, 0.05, None),
    (7.306, 0.282, (1.6448, 22.44)),
    (3.317, 0.36, None),  # 5
    (-34.09, 0.769, (1.5439, 55.95)),
    (-4.559, 0.274, None),
    (-4.255, 0.352, (1.6355, 23.97)),
    (-14.203, 0.36, None),
    (2.921, 0.553, (1.5352, 56.12)),  # 10
    (-11.347, 0.735, None),
    (-1.451, 0.272, (1.713, 53.87)),
    (-6.576, 0.35, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.14, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.58356, 1.7997e-04, -4.7376e-03, -2.3614e-02, -2.628e-03, -8.6147e-03, 7.4042e-03, -9.3346e-03),
    3: (11.188, -1.2946e-01, 8.7407e-02, -3.7689e-02, -3.4357e-02, 9.3847e-03, 6.5047e-03, -5.0114e-03),
    4: (31.434, -1.5158e-01, 1.9162e-01, -5.8173e-02, -2.7098e-02, 1.069e-02, 1.4604e-02, -8.3453e-03),
    5: (5.474, -3.4011e-02, 7.2101e-02, -2.7239e-02, 1.9572e-02, -3.2875e-02, 4.4563e-02, -1.8243e-02),
    6: (0.0, -6.3989e-02, -1.3081e-02, -1.4954e-02, -1.2132e-02, 3.525e-02, -1.7915e-02, 1.9008e-02),
    7: (-33.785, -7.7035e-02, -1.697e-02, 1.1895e-02, 6.5607e-03, -1.3451e-02, 9.1031e-03, -1.1216e-03),
    8: (-53.108, -1.2624e-01, 7.2115e-02, -1.3606e-02, -3.9685e-04, 2.4319e-03, -1.2706e-03, 1.1362e-04),
    9: (-110.11, -1.194e-01, 5.968e-02, -1.3245e-03, -2.1541e-03, -3.2584e-04, 1.1455e-04, -3.793e-07),
    10: (-3.6788, -6.4529e-02, 4.5994e-03, -6.5132e-04, -9.9552e-04, 6.0941e-04, -1.8813e-04, 1.8889e-05),
    11: (0.0, 3.0758e-02, -2.9969e-02, 9.0427e-03, -1.5822e-03, 1.694e-04, -1.6443e-05, 1.1864e-06),
    12: (-1.7205, 2.2042e-02, -1.5705e-02, 5.8173e-03, -9.9019e-04, 8.9653e-05, -4.2315e-06, 8.3629e-08),
    13: (-14.414, 5.0881e-03, -8.2606e-03, 2.655e-03, -5.1156e-04, 5.2735e-05, -2.6551e-06, 5.9824e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10613298B2/embodiment-1")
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
