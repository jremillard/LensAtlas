"""US11194131B2/embodiment-1: miniature camera lens, 7 elements, 4.386 mm, f/1.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.386 / 1.66
HALF_FIELD = 37.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.382, None),  # 1: stop
    (2.015, 0.601, (1.5441, 55.93)),
    (4.164, 0.161, None),
    (4.534, 0.418, (1.5441, 55.93)),
    (-198.42, 0.025, None),  # 5
    (4.669, 0.228, (1.6713, 19.24)),
    (2.654, 0.462, None),
    (20.371, 0.478, (1.5441, 55.93)),
    (39.331, 0.103, None),
    (-4.443, 0.333, (1.7174, 29.62)),  # 10
    (-4.445, 0.157, None),
    (2.192, 0.532, (1.5441, 55.93)),
    (4.162, 0.592, None),
    (-20.286, 0.689, (1.7174, 29.62)),
    (3.427, 0.3, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.211, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.068178, -7.1462e-03, -7.2264e-03, 6.1334e-03, -6.5541e-03, 1.4054e-03, 0.0, 0.0),
    3: (-14.899, -2.9525e-02, -1.031e-02, 7.0167e-03, 0.0, 0.0, 0.0, 0.0),
    4: (-7.8809, -5.4962e-02, -1.8053e-02, 3.6336e-02, -1.0096e-02, 0.0, 0.0, 0.0),
    5: (-10.0, -4.9215e-02, 1.6473e-02, -4.8998e-03, -7.773e-04, 0.0, 0.0, 0.0),
    6: (-0.035162, -6.2431e-02, 4.4816e-02, -6.5884e-02, 4.1996e-02, -7.8264e-03, 0.0, 0.0),
    7: (2.7756, -6.3488e-02, 1.9265e-02, -3.6151e-02, 1.9971e-02, -1.3852e-03, 0.0, 0.0),
    8: (10.0, -5.0629e-02, 1.311e-02, -4.1495e-02, 5.4634e-02, -5.4013e-02, 1.8706e-02, 0.0),
    9: (-50.0, 6.7043e-03, -1.2631e-01, 7.678e-02, -2.5515e-02, 3.1454e-03, 3.4263e-04, 0.0),
    10: (4.2422, 7.3806e-02, -1.4635e-01, 2.2287e-02, 1.1704e-01, -9.3236e-02, 2.8546e-02, -3.3128e-03),
    11: (-8.4124, -5.4532e-02, -2.888e-02, 1.4572e-02, 3.5297e-02, -2.4808e-02, 5.7853e-03, -4.5926e-04),
    12: (-0.27262, -7.3722e-02, -2.4331e-02, 1.975e-02, -9.8091e-03, 2.2788e-03, -1.8166e-04, 0.0),
    13: (-1.1377, 5.1582e-02, -7.3778e-02, 3.4769e-02, -1.0404e-02, 1.9617e-03, -2.1103e-04, 9.745e-06),
    14: (-10.0, -9.0165e-02, 1.9631e-02, 2.7293e-03, -1.8419e-03, 3.2706e-04, -2.6136e-05, 8.0231e-07),
    15: (-0.42966, -9.2729e-02, 2.62e-02, -6.9505e-03, 1.3126e-03, -1.4836e-04, 8.9427e-06, -2.2205e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11194131B2/embodiment-1")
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
