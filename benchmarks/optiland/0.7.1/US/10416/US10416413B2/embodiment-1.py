"""US10416413B2/embodiment-1: miniature camera lens, 6 elements, 4.465 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.465 / 2.2
HALF_FIELD = 40.94

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2, None),  # 1: stop
    (1.924, 0.477, (1.713, 53.87)),
    (6.731, 0.048, None),
    (6.846, 0.268, (1.6448, 22.44)),
    (3.155, 0.395, None),  # 5
    (-21.974, 0.732, (1.5439, 55.95)),
    (-5.061, 0.296, None),
    (-4.314, 0.322, (1.7174, 29.52)),
    (-11.348, 0.334, None),
    (3.422, 0.555, (1.5352, 56.12)),  # 10
    (-9.419, 0.824, None),
    (-1.421, 0.27, (1.5352, 56.12)),
    (-8.853, 0.35, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.152, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.42127, 3.5262e-03, -4.7376e-03, -1.7596e-02, 1.6781e-03, -9.1079e-03, 4.8191e-03, -7.5956e-03),
    3: (14.174, -1.2939e-01, 9.0921e-02, -3.4313e-02, -3.3589e-02, 7.6289e-03, 4.5401e-03, -3.063e-03),
    4: (29.959, -1.5523e-01, 1.8881e-01, -5.6314e-02, -2.5944e-02, 7.7607e-03, 1.1472e-02, -5.5843e-03),
    5: (5.5457, -3.3081e-02, 7.233e-02, -2.7475e-02, 2.0029e-02, -3.1726e-02, 4.3833e-02, -1.9446e-02),
    6: (0.0, -6.3012e-02, -1.1827e-02, -1.6059e-02, -1.3325e-02, 3.4069e-02, -1.8319e-02, 1.9268e-02),
    7: (-30.383, -7.2391e-02, -1.9047e-02, 9.4718e-03, 6.225e-03, -1.2977e-02, 9.3967e-03, -1.1523e-03),
    8: (-41.046, -1.3038e-01, 7.1095e-02, -1.3758e-02, -2.5754e-04, 2.5176e-03, -1.274e-03, 1.1749e-04),
    9: (-42.024, -1.2041e-01, 5.9589e-02, -1.3191e-03, -2.1521e-03, -3.2448e-04, 1.1469e-04, -5.9848e-07),
    10: (-4.4647, -6.5021e-02, 4.4961e-03, 2.0401e-05, -9.7391e-04, 5.8531e-04, -1.9173e-04, 2.1086e-05),
    11: (0.0, 3.2401e-02, -2.9936e-02, 9.0799e-03, -1.5856e-03, 1.6778e-04, -1.6873e-05, 1.0842e-06),
    12: (-1.7142, 2.2126e-02, -1.5695e-02, 5.8182e-03, -9.9022e-04, 8.9644e-05, -4.2327e-06, 8.36e-08),
    13: (-17.491, 4.6356e-03, -8.3202e-03, 2.6509e-03, -5.1177e-04, 5.2722e-05, -2.6555e-06, 5.9615e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10416413B2/embodiment-1")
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
