"""US11906704B2/embodiment-3: wide-angle lens, 6 elements, 2.892 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.892 / 2.15
HALF_FIELD = 53.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.916, None),  # 1: stop
    (-6.79, 0.341, (1.67, 19.39)),
    (12.015, 0.375, None),
    (1.567, 0.275, (1.6501, 21.44)),
    (1.872, 0.352, None),  # 5
    (4.313, 0.703, (1.5444, 55.82)),
    (-2.112, 0.274, None),
    (11.012, 0.349, (1.661, 20.53)),
    (9.001, 0.724, None),
    (-1.801, 0.851, (1.5346, 55.69)),  # 10
    (-0.743, 0.086, None),
    (1.902, 0.34, (1.67, 19.39)),
    (0.658, 0.5, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.372, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (5.3847, 1.8157e-01, -1.3104e-01, 9.0179e-02, -4.8428e-02, 1.7393e-02, -3.694e-03, 3.5476e-04, 0.0, 0.0),
    3: (99.545, 2.4238e-01, -1.3534e-01, 7.134e-02, 3.696e-02, -8.4212e-02, 5.1054e-02, -1.0363e-02, 0.0, 0.0),
    4: (0.31134, 5.4069e-02, -4.8923e-02, 4.0761e-02, 2.2066e-01, -8.0325e-01, 1.0682e+00, -6.1738e-01, 0.0, 0.0),
    5: (3.4799, -4.6633e-03, -2.2715e-02, -3.8483e-02, 5.2168e-01, -2.0049e+00, 3.0958e+00, -2.1417e+00, 0.0, 0.0),
    6: (19.952, -4.5519e-02, -6.0431e-02, 9.1289e-02, -3.0458e-01, 3.6792e-01, -1.8658e-01, 2.1248e-02, 0.0, 0.0),
    7: (1.8073, -1.4014e-01, 1.2346e-01, -1.3414e-01, 5.4232e-02, 1.2434e-01, -2.3191e-01, 1.2824e-01, 0.0, 0.0),
    8: (84.539, -2.5034e-01, 8.1797e-02, -9.6128e-02, 2.0365e-01, -2.6179e-01, 1.8919e-01, -4.8015e-02, -3.5698e-03, 0.0),
    9: (-99.9, -8.9885e-02, 3.2491e-03, 5.3424e-02, -5.4313e-02, 4.4047e-02, -3.1923e-02, 1.5973e-02, -3.3278e-03, 0.0),
    10: (-11.189, -1.484e-01, 2.2534e-01, -2.6164e-01, 2.5926e-01, -1.7744e-01, 7.879e-02, -2.1938e-02, 3.493e-03, -2.4261e-04),
    11: (-4.2549, -2.2928e-01, 3.0576e-01, -3.6847e-01, 3.4013e-01, -2.1738e-01, 9.3774e-02, -2.5599e-02, 3.9289e-03, -2.5686e-04),
    12: (-11.226, -1.9416e-01, 8.6681e-02, -6.7867e-02, 2.768e-02, 3.3317e-03, -9.3019e-03, 4.128e-03, -7.69e-04, 5.2122e-05),
    13: (-4.5125, -1.0046e-01, 4.0802e-02, -1.3075e-02, 3.1614e-03, -5.8737e-04, 7.9918e-05, -7.2523e-06, 3.86e-07, -9.06e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11906704B2/embodiment-3")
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
