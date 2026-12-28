"""US11378778B2/embodiment-1: miniature camera lens, 6 elements, 3.5 mm, f/1.8. Optiland 0.7.1.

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
HALF_FIELD = 40.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.313, None),  # 1: stop
    (1.748, 0.458, (1.5445, 55.99)),
    (4.326, 0.067, None),
    (2.914, 0.22, (1.6614, 20.41)),
    (2.742, 0.329, None),  # 5
    (-6.434, 0.602, (1.5445, 55.99)),
    (-2.898, 0.06, None),
    (10.624, 0.25, (1.6355, 23.97)),
    (3.348, 0.337, None),
    (-11.706, 0.794, (1.5445, 55.99)),  # 10
    (-1.158, 0.384, None),
    (-34.022, 0.459, (1.5352, 56.12)),
    (1.199, 0.555, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.186, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.67411, -7.4597e-03, 3.0058e-02, -3.9005e-02, 2.5529e-02, 0.0, 0.0, 0.0),
    3: (-3.2096, -5.1378e-02, 1.3422e-04, 7.5058e-02, -8.3114e-02, 3.4701e-02, 0.0, 0.0),
    4: (4.0637, -1.4754e-01, 4.067e-02, -1.4339e-01, 2.4481e-01, -1.2836e-01, 6.3292e-03, 0.0),
    5: (1.3632, -5.3118e-02, -9.3816e-02, 1.9573e-01, -2.2588e-01, 1.6313e-01, 0.0, 0.0),
    6: (-36.549, -1.1677e-02, -2.2779e-01, 4.3352e-01, -6.3371e-01, 3.7227e-01, 0.0, 0.0),
    7: (-0.89038, -9.754e-02, 3.419e-02, -1.5421e-01, 9.3304e-02, 0.0, 0.0, 0.0),
    8: (-90.0, -3.8805e-01, 3.7913e-01, -5.2169e-01, 2.7841e-01, -2.8837e-02, 0.0, 0.0),
    9: (-29.662, -2.5586e-01, 2.8081e-01, -3.2942e-01, 2.2978e-01, -9.5528e-02, 1.925e-02, 0.0),
    10: (41.795, -6.2594e-02, 1.1091e-02, 4.1072e-02, -4.2622e-02, 1.6079e-02, -2.0497e-03, 0.0),
    11: (-5.0901, -2.0655e-01, 2.1908e-01, -2.089e-01, 1.3956e-01, -5.0679e-02, 9.2095e-03, -6.6534e-04),
    12: (90.0, -1.4043e-01, 5.6431e-02, -1.4435e-02, 3.6711e-03, -7.0706e-04, 7.5053e-05, -3.2293e-06),
    13: (-5.2468, -7.5331e-02, 3.2592e-02, -1.0447e-02, 2.1771e-03, -2.7467e-04, 1.8938e-05, -5.4456e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11378778B2/embodiment-1")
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
