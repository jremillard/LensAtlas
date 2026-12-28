"""US11209626B2/embodiment-1: miniature camera lens, 7 elements, 3.683 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.683 / 1.6
HALF_FIELD = 42.295

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.28, None),  # 1: stop
    (2.407, 0.348, (1.7114, 30.23)),
    (5.762, 0.07, None),
    (8.55, 0.496, (1.5473, 55.81)),
    (25.577, 0.082, None),  # 5
    (4.666, 0.186, (1.6464, 23.54)),
    (2.291, 0.169, None),
    (6.766, 0.578, (1.5473, 55.81)),
    (-2.692, 0.343, None),
    (-1.234, 0.419, (1.6464, 23.54)),  # 10
    (-1.762, 0.049, None),
    (2.48, 0.473, (1.5473, 55.81)),
    (4.385, 0.414, None),
    (5.372, 0.655, (1.7114, 30.23)),
    (2.303, 0.559, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.143, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (1.3089, -8.267e-03, 1.5681e-02, -7.2033e-02, 1.0349e-01, -6.938e-02, 2.0587e-02, -4.51e-04, -1.4485e-03, 3.2076e-04),
    3: (19.043, 3.1918e-02, -1.0432e-02, 7.0361e-03, 1.4609e-03, 8.2053e-04, -7.6654e-04, -4.8652e-04, -5.0123e-04, 3.9254e-04),
    4: (25.634, 7.1505e-02, 3.0142e-03, -8.8426e-03, -2.5558e-02, 2.9636e-02, -3.8255e-03, -6.3588e-03, 2.5492e-03, -1.3422e-04),
    5: (193.02, -6.1988e-03, 2.0392e-02, -1.5721e-01, 1.2594e-01, -4.0588e-02, 1.2588e-02, 1.3793e-03, 2.0053e-04, -1.4762e-03),
    6: (-33.535, -2.3028e-01, 2.0135e-01, -2.9325e-01, 2.9162e-01, -1.4299e-01, 2.4778e-02, 2.1563e-02, -1.3449e-02, 1.676e-03),
    7: (2.0595, -2.7963e-01, 2.3822e-01, -3.7028e-01, 4.6391e-01, -3.6184e-01, 1.4997e-01, -2.5284e-02, 2.3413e-03, -1.4365e-03),
    8: (18.437, -3.4826e-02, 6.902e-03, -4.3935e-02, 2.5057e-02, -1.7599e-02, 5.1154e-03, 3.0086e-03, 1.7533e-03, -1.4532e-03),
    9: (-0.12661, -1.9247e-02, 5.4781e-02, -9.4306e-02, 4.3746e-02, 2.3963e-02, -1.461e-02, 1.1961e-03, -2.1387e-03, 7.8201e-04),
    10: (-0.21822, 1.0245e-01, -4.5448e-02, -4.7081e-02, 1.4813e-01, -7.1098e-02, 6.3256e-03, 6.5773e-04, 1.6071e-03, -6.1429e-04),
    11: (0.20931, 4.1244e-03, -6.2215e-02, 8.2296e-02, -3.6123e-02, 1.1571e-02, -1.8707e-03, -7.57e-05, -1.3611e-04, 7.6986e-05),
    12: (-9.3439, 3.8842e-02, -1.0447e-01, 7.0041e-02, -2.913e-02, 5.6884e-03, -5.5532e-04, 3.778e-05, 1.73e-05, -1.1261e-05),
    13: (-0.28528, 1.3116e-02, -3.459e-02, 9.0911e-03, -9.3686e-04, -8.0099e-05, -8.5938e-06, 2.8108e-06, 1.0949e-06, -9.8371e-08),
    14: (1.6708, -2.1205e-01, 7.9623e-02, -1.4971e-02, 1.4038e-03, -3.6369e-05, -3.6961e-06, 3.3894e-07, 3.2998e-09, -2.4421e-09),
    15: (-0.61198, -1.9173e-01, 8.2299e-02, -2.7325e-02, 6.0873e-03, -8.3202e-04, 6.5241e-05, -2.804e-06, 7.9145e-08, -2.1463e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11209626B2/embodiment-1")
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
