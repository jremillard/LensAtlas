"""US11567301B2/embodiment-2: miniature camera lens, 7 elements, 5.207 mm, f/1.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.207 / 1.58
HALF_FIELD = 40.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.739, None),  # 1: stop
    (2.103, 0.982, (1.497, 81.61)),
    (6.682, 0.14, None),
    (4.898, 0.23, (1.67, 19.39)),
    (4.015, 0.372, None),  # 5
    (11.578, 0.235, (1.67, 19.39)),
    (8.632, 0.182, None),
    (-843.139, 0.55, (1.5444, 55.82)),
    (493.509, 0.269, None),
    (3.513, 0.29, (1.5661, 37.71)),  # 10
    (3.512, 0.328, None),
    (2.244, 0.525, (1.5444, 55.82)),
    (5.348, 0.813, None),
    (-5.976, 0.356, (1.5346, 55.69)),
    (5.339, 0.264, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.452, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.50111, 2.7664e-03, 7.2731e-03, -6.3559e-03, 3.7645e-03, -1.262e-03, 2.3899e-04, -2.5118e-05),
    3: (-9.2708, -2.4092e-02, 1.4163e-02, -6.159e-03, 2.1152e-03, -6.8461e-04, 1.5346e-04, -1.5288e-05),
    4: (8.5473, -5.337e-02, 2.0269e-02, 3.081e-03, -7.9474e-03, 4.1793e-03, -1.0449e-03, 1.2099e-04),
    5: (6.4485, -3.5958e-02, 4.5032e-03, 2.2704e-02, -3.0087e-02, 1.8525e-02, -6.1214e-03, 8.1292e-04),
    6: (-77.14, -3.9762e-02, 9.7612e-03, -3.1588e-02, 3.4404e-02, -2.44e-02, 9.7335e-03, -1.5038e-03),
    7: (-16.468, -4.7023e-02, 4.0578e-02, -7.7567e-02, 7.9921e-02, -5.009e-02, 1.7232e-02, -2.237e-03),
    8: (99.0, -4.3282e-02, 4.0536e-02, -5.9095e-02, 5.136e-02, -2.9957e-02, 9.4723e-03, -1.106e-03),
    9: (-98.616, -6.6546e-02, 2.7253e-02, -2.2635e-02, 1.2086e-02, -4.4634e-03, 9.1762e-04, -7.4525e-05),
    10: (-6.3228, -8.8297e-02, 6.7234e-02, -4.5927e-02, 1.6957e-02, -3.7564e-03, 4.3112e-04, -1.7005e-05),
    11: (-6.0543, -1.3548e-01, 9.5728e-02, -5.0138e-02, 1.4689e-02, -2.2771e-03, 1.7399e-04, -5.0552e-06),
    12: (-3.5083, -6.0201e-02, 1.2812e-02, -2.8781e-03, -8.7733e-04, 4.24e-04, -5.4202e-05, 2.2806e-06),
    13: (-81.699, 2.6696e-02, -3.4807e-02, 1.4339e-02, -3.8737e-03, 6.2391e-04, -5.218e-05, 1.7272e-06),
    14: (0.24409, -1.3423e-01, 4.467e-02, -6.7406e-03, 5.6928e-04, -2.7203e-05, 6.7379e-07, -6.423e-09),
    15: (-15.138, -8.7472e-02, 2.9095e-02, -6.2714e-03, 8.8206e-04, -7.7404e-05, 3.7417e-06, -7.4484e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11567301B2/embodiment-2")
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
