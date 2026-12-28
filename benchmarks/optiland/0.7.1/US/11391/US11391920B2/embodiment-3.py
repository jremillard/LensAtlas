"""US11391920B2/embodiment-3: miniature camera lens, 6 elements, 3.441 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.441 / 1.8
HALF_FIELD = 41.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.084, None),  # 1: stop
    (2.244, 0.263, (1.5445, 55.99)),
    (2.39, 0.139, None),
    (-23.037, 0.22, (1.6614, 20.41)),
    (7.36, 0.06, None),  # 5
    (1.38, 0.654, (1.5445, 55.99)),
    (9.794, 0.229, None),
    (7.098, 0.25, (1.6355, 23.97)),
    (3.326, 0.551, None),
    (-7.424, 0.53, (1.5445, 55.99)),  # 10
    (-2.178, 0.308, None),
    (1.306, 0.586, (1.5352, 56.12)),
    (0.898, 0.555, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.446, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.1461, -2.5141e-02, -9.744e-02, 5.4074e-02, -2.975e-02, 0.0, 0.0, 0.0),
    3: (-8.0639, 4.9695e-02, -3.9042e-01, 2.5012e-01, -5.5564e-02, 0.0, 0.0, 0.0),
    4: (90.0, 1.3288e-01, -5.7329e-01, 7.5635e-01, -4.5914e-01, 1.0742e-01, 0.0, 0.0),
    5: (12.472, -1.5852e-01, -1.2552e-01, 5.0661e-01, -4.5528e-01, 1.3098e-01, 0.0, 0.0),
    6: (0.045219, -2.8938e-01, 2.8715e-01, -2.6432e-01, 1.2326e-01, -3.1358e-02, 0.0, 0.0),
    7: (-41.88, 1.262e-02, -2.8541e-02, -7.8867e-02, 9.5723e-02, -2.6574e-02, -3.8162e-03, 0.0),
    8: (26.463, -2.5001e-01, 1.439e-01, -2.7693e-01, 3.9388e-01, -2.1343e-01, 3.7006e-02, 0.0),
    9: (2.0098, -1.9737e-01, 1.1351e-01, -1.159e-01, 1.3927e-01, -6.6978e-02, 7.5627e-03, 1.2575e-03),
    10: (7.9495, 3.6826e-02, -3.0437e-02, 1.2361e-02, -2.213e-02, 1.0206e-02, -1.3784e-03, 0.0),
    11: (-1.2404, -1.8059e-01, 4.1788e-01, -5.5491e-01, 4.6615e-01, -2.4401e-01, 7.0272e-02, -8.2502e-03),
    12: (-8.4362, -1.1183e-01, 3.8107e-02, -1.3325e-02, 4.8443e-03, -1.0631e-03, 1.174e-04, -5.1291e-06),
    13: (-3.4734, -7.2246e-02, 2.5895e-02, -6.6867e-03, 1.1525e-03, -1.2903e-04, 8.6283e-06, -2.6202e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11391920B2/embodiment-3")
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
