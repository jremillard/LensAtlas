"""US11314054B2/embodiment-3: miniature camera lens, 6 elements, 3.807 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.807 / 2
HALF_FIELD = 40.335

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.05, None),  # 1: stop
    (2.209, 0.493, (1.5449, 55.93)),
    (-11.814, 0.103, None),
    (-9.883, 0.396, (1.5449, 55.93)),
    (-8.995, 0.035, None),  # 5
    (3.266, 0.22, (1.6713, 19.24)),
    (1.994, 0.382, None),
    (37.402, 0.293, (1.651, 21.51)),
    (8.37, 0.29, None),
    (-11.189, 0.708, (1.5449, 55.93)),  # 10
    (-1.132, 0.437, None),
    (-5.962, 0.402, (1.5449, 55.93)),
    (1.5, 0.781, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.2255, -4.1382e-02, -1.1062e-01, 7.4626e-02, 1.1427e-01, -5.9316e-01, 6.872e-01, -2.5757e-01),
    3: (0.0, -9.1529e-02, 1.3472e-02, -2.722e-02, 3.0163e-02, -1.6938e-02, 0.0, 0.0),
    4: (0.0, 5.9826e-02, 5.3696e-02, 9.6316e-03, 1.3267e-02, -1.5645e-03, -2.7986e-02, 1.4043e-02),
    5: (0.0, 6.0057e-02, -5.1264e-02, 2.49e-02, 2.8876e-04, 3.6802e-03, 0.0, 0.0),
    6: (0.0, -1.6453e-01, 6.6962e-03, 5.1929e-03, 7.072e-03, 7.9704e-03, 2.2454e-02, -1.6036e-02),
    7: (-8.7884, -1.5318e-02, -1.8875e-02, 4.8486e-02, -8.5427e-03, -6.7282e-03, 6.6775e-03, 1.666e-03),
    8: (0.0, -1.5349e-01, 7.0272e-02, 5.1188e-03, -2.126e-02, -6.9447e-03, 1.7134e-02, -7.8502e-03),
    9: (0.0, -1.7249e-01, 4.99e-02, -7.7983e-04, -4.8044e-03, -2.4933e-03, 1.5712e-03, 3.6291e-04),
    10: (-9.1605, -5.6558e-02, -3.5644e-02, 1.9081e-02, -1.8166e-04, -3.9686e-03, -1.3692e-04, 6.8853e-04),
    11: (-3.431, -6.7449e-02, 1.9979e-02, -2.5583e-03, -1.2207e-03, 5.9278e-04, 3.6955e-04, -1.3932e-04),
    12: (0.0, -3.1718e-02, 8.5085e-03, -6.5209e-04, 2.8367e-05, -1.6453e-06, -1.1738e-07, 1.6465e-08),
    13: (-8.847, -3.3183e-02, 5.9165e-03, -8.0486e-04, 3.6867e-05, 2.1527e-08, -5.9306e-08, 1.014e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11314054B2/embodiment-3")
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
