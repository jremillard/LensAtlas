"""US10795124B2/embodiment-1: miniature camera lens, 6 elements, 4.383 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.383 / 2.2
HALF_FIELD = 41.33

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.16, None),  # 1: stop
    (1.974, 0.49, (1.5891, 61.25)),
    (17.591, 0.04, None),
    (5.934, 0.23, (1.6613, 20.37)),
    (3.167, 0.34, None),  # 5
    (-4.919, 0.23, (1.6713, 19.24)),
    (-8.83, 0.247, None),
    (16.429, 0.448, (1.713, 53.87)),
    (-29.782, 0.711, None),
    (3061.659, 0.498, (1.5352, 56.09)),  # 10
    (-2.286, 0.859, None),
    (-1.893, 0.31, (1.5352, 56.09)),
    (6.735, 0.139, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 1.366e-03, 1.3778e-02, -2.0797e-02, 9.241e-03, 8.5272e-03, -3.6547e-03, 0.0),
    3: (0.0, 3.7383e-02, -2.8539e-02, 1.3583e-02, 1.6197e-02, 1.1218e-02, -2.7059e-03, -3.6136e-03),
    4: (10.96, -5.5109e-04, -2.8709e-02, 2.5258e-02, 1.956e-02, 1.0476e-03, -3.6658e-03, -2.6762e-03),
    5: (0.0, -5.0532e-02, -2.4867e-03, -5.5358e-03, 2.8626e-03, 8.8479e-03, 5.4602e-03, -5.0866e-03),
    6: (14.634, -3.9059e-02, 5.6216e-02, -7.3988e-03, -6.5098e-04, 7.8467e-04, 5.2269e-04, 2.1788e-03),
    7: (29.169, -3.4093e-02, 8.9606e-02, 1.3354e-02, -1.3128e-02, 8.8851e-04, -5.7407e-03, 3.4156e-03),
    8: (0.0, -9.0657e-02, 3.6916e-02, -1.1967e-03, -4.8205e-04, 5.8351e-04, -3.852e-04, 1.2254e-04),
    9: (0.0, -7.8889e-02, 8.7949e-03, -2.6882e-03, 2.6471e-03, -6.8172e-04, -1.1823e-05, 1.2998e-04),
    10: (-679.16, -1.7014e-02, 2.0292e-03, -3.5132e-03, 4.7198e-04, -4.303e-06, -6.3638e-06, 1.7874e-06),
    11: (-0.38549, 4.0299e-02, 3.0306e-03, -1.9838e-03, 2.5144e-04, -4.2168e-06, -9.5163e-07, -4.5805e-08),
    12: (-4.748, -3.2822e-02, 7.1629e-03, 3.8143e-05, -6.983e-05, -5.3118e-06, 1.4711e-06, -6.6733e-08),
    13: (3.255, -2.9629e-02, 3.1949e-03, -2.3302e-04, 5.1666e-06, -4.8575e-06, 8.2075e-07, -3.7508e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10795124B2/embodiment-1")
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
