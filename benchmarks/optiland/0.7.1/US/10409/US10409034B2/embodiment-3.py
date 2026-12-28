"""US10409034B2/embodiment-3: miniature camera lens, 6 elements, 4.449 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.449 / 2.2
HALF_FIELD = 41.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2, None),  # 1: stop
    (1.715, 0.591, (1.5439, 55.95)),
    (10.367, 0.049, None),
    (6.178, 0.27, (1.6448, 22.44)),
    (2.878, 0.471, None),  # 5
    (-472.983, 0.531, (1.5439, 55.95)),
    (-5.918, 0.232, None),
    (-3.746, 0.413, (1.6355, 23.97)),
    (-10.573, 0.313, None),
    (3.18, 0.442, (1.741, 52.64)),  # 10
    (-116.617, 0.892, None),
    (-1.441, 0.294, (1.713, 53.87)),
    (-5.749, 0.35, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.142, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.30389, 5.865e-03, 5.6878e-04, -1.8042e-02, 3.9165e-03, -4.1161e-03, 6.7343e-03, -1.0287e-02),
    3: (44.281, -1.2423e-01, 1.1177e-01, -3.7383e-02, -4.1406e-02, 3.9467e-03, 7.2832e-03, -1.4124e-03),
    4: (24.467, -1.4087e-01, 1.8551e-01, -6.4125e-02, -3.2558e-02, 4.1102e-03, 1.1943e-02, -7.7114e-04),
    5: (4.9734, -4.3848e-02, 8.8717e-02, -4.1824e-02, 1.2612e-02, -2.2376e-02, 5.3579e-02, -3.1732e-02),
    6: (0.0, -7.2178e-02, -1.6962e-02, -1.3355e-02, -2.0896e-02, 2.8517e-02, -1.9807e-02, 1.5486e-02),
    7: (-37.225, -7.5194e-02, -2.7516e-02, 6.9807e-03, 6.2386e-03, -1.3249e-02, 7.9794e-03, -7.0905e-04),
    8: (-37.774, -1.1437e-01, 7.6572e-02, -1.5052e-02, -4.5779e-04, 2.2207e-03, -1.2949e-03, 1.796e-04),
    9: (-9.4587, -1.1773e-01, 5.8477e-02, -1.0497e-03, -2.068e-03, -3.081e-04, 1.1337e-04, -2.0147e-06),
    10: (-1.2292, -5.8477e-02, 8.6225e-04, -2.9036e-04, -9.19e-04, 5.9285e-04, -1.9204e-04, 2.3038e-05),
    11: (0.0, 2.8401e-02, -3.0672e-02, 8.9526e-03, -1.6183e-03, 1.7778e-04, -1.411e-05, 8.5773e-07),
    12: (-1.5648, 2.352e-02, -1.5564e-02, 5.8204e-03, -9.9131e-04, 8.9466e-05, -4.2384e-06, 8.5849e-08),
    13: (-18.645, 3.804e-03, -8.2471e-03, 2.6979e-03, -5.1284e-04, 5.2829e-05, -2.6883e-06, 6.0305e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10409034B2/embodiment-3")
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
