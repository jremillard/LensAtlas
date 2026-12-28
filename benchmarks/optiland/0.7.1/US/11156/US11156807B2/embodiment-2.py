"""US11156807B2/embodiment-2: miniature camera lens, 6 elements, 3.5 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.5 / 1.8
HALF_FIELD = 41.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.319, None),  # 1: stop
    (1.672, 0.347, (1.5445, 55.99)),
    (2.284, 0.19, None),
    (2.163, 0.22, (1.6614, 20.41)),
    (1.753, 0.06, None),  # 5
    (2.555, 0.514, (1.5445, 55.99)),
    (-79.708, 0.367, None),
    (-50.169, 0.25, (1.6355, 23.97)),
    (4.643, 0.2, None),
    (62.317, 1.135, (1.5445, 55.99)),  # 10
    (-0.863, 0.204, None),
    (-5.036, 0.471, (1.5352, 56.12)),
    (1.031, 0.555, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.278, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.98543, -2.2529e-02, -1.1065e-03, -8.0511e-03, -8.5889e-04, 0.0, 0.0, 0.0),
    3: (-4.419, -8.2102e-03, 2.7854e-02, -2.5315e-02, 1.4788e-02, 0.0, 0.0, 0.0),
    4: (0.42017, -2.0504e-01, 1.213e-02, 4.6396e-02, -2.7573e-02, 0.0, 0.0, 0.0),
    5: (-2.8923, -1.2009e-01, -5.0515e-02, 1.1676e-01, -5.8137e-02, 0.0, 0.0, 0.0),
    6: (3.7802, -4.9096e-02, -5.0786e-02, -6.8514e-02, 1.3471e-01, -1.0905e-01, 0.0, 0.0),
    7: (-62.355, -4.9025e-02, -6.9383e-03, 3.0976e-02, -2.1892e-01, 3.4504e-01, -2.7637e-01, 8.5752e-02),
    8: (81.924, -3.504e-01, 3.3033e-01, -6.3515e-01, 6.6343e-01, -3.1501e-01, 5.6302e-02, 0.0),
    9: (-78.658, -2.6324e-01, 3.4498e-01, -5.2208e-01, 4.5712e-01, -1.8669e-01, 2.8159e-02, 0.0),
    10: (-69.092, -1.3775e-01, 2.1445e-01, -2.6976e-01, 1.6308e-01, -4.5381e-02, 3.9869e-03, 0.0),
    11: (-3.7703, -1.3047e-01, 1.4131e-01, -1.4293e-01, 1.0121e-01, -4.7264e-02, 1.2672e-02, -1.3916e-03),
    12: (-90.0, -7.8016e-03, -4.0596e-02, 2.2591e-02, -4.9194e-03, 5.0441e-04, -2.0427e-05, 0.0),
    13: (-6.0122, -2.7619e-02, 2.8689e-03, 2.2097e-04, -1.0323e-04, 4.7465e-06, 8.8038e-07, -6.9435e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11156807B2/embodiment-2")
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
