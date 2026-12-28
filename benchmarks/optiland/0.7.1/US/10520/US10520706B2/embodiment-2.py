"""US10520706B2/embodiment-2: miniature camera lens, 6 elements, 3.801 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.801 / 2.1
HALF_FIELD = 38.085

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.076, None),  # 1: stop
    (2.1431, 0.23, (1.6713, 19.24)),
    (1.7526, 0.151, None),
    (1.8637, 0.597, (1.5445, 55.99)),
    (-13.4349, 0.42, None),  # 5
    (-122.4588, 0.295, (1.6713, 19.24)),
    (7.9077, 0.337, None),
    (-2.7637, 0.908, (1.5449, 55.93)),
    (-1.291, 0.03, None),
    (5.8643, 0.218, (1.804, 46.57)),  # 10
    (17.3884, 0.437, None),
    (-6.9127, 0.478, (1.5352, 56.09)),
    (1.573, 0.397, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.2145, -6.0911e-02, 2.0299e-02, -4.5845e-02, -1.0078e-01, 2.626e-01, -2.085e-01, 5.6478e-02),
    3: (-5.4446, -2.4316e-02, 2.6957e-02, -2.5222e-01, 3.9402e-01, -3.3959e-01, 1.8891e-01, -5.1632e-02),
    4: (-4.3153, 4.3702e-02, 1.7159e-02, -8.5364e-02, 1.1682e-01, -9.0889e-02, 3.768e-02, -1.5499e-03),
    5: (67.867, -5.9204e-02, 8.8941e-03, 6.3498e-02, -2.1521e-01, 3.2222e-01, -2.4564e-01, 7.9317e-02),
    6: (-99.451, -2.2825e-01, 1.7489e-03, 2.9735e-02, 1.5096e-02, 2.638e-02, -2.1225e-02, -1.0883e-03),
    7: (-45.56, -1.4019e-01, -6.7294e-04, 1.6355e-02, 9.4149e-03, 4.1603e-03, -3.9574e-03, 4.3202e-05),
    8: (3.397, 5.667e-02, -8.4461e-02, 1.8267e-02, 1.4552e-04, -1.1692e-02, 4.3925e-03, 3.63e-03),
    9: (-2.5562, -8.5678e-02, 2.6492e-02, -7.2059e-03, -1.4349e-03, -3.9376e-04, -9.3773e-05, 3.8419e-04),
    10: (4.3542, -4.5645e-02, 9.0366e-03, -3.0071e-03, -7.3864e-04, 5.1833e-05, 8.5565e-05, -7.975e-06),
    11: (71.221, 1.7517e-02, -9.1338e-03, -5.6901e-04, 1.2027e-04, -5.2472e-06, -5.3685e-07, 1.7741e-06),
    12: (-1.7874, -3.5356e-03, 2.6079e-03, 2.7996e-04, -1.8467e-04, -3.5233e-05, -5.1888e-07, 1.7709e-06),
    13: (-5.8263, -3.8442e-02, 9.5716e-03, -1.6148e-03, 8.1301e-05, 5.2383e-06, -5.6154e-08, -6.6513e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10520706B2/embodiment-2")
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
