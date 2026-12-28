"""US10156705B1/embodiment-2: miniature camera lens, 6 elements, 4.61 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.61 / 2.2
HALF_FIELD = 40.065

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2, None),  # 1: stop
    (1.666, 0.64, (1.5439, 55.95)),
    (22.819, 0.05, None),
    (5.74, 0.204, (1.6448, 22.44)),
    (2.505, 0.48, None),  # 5
    (110.891, 0.453, (1.5439, 55.95)),
    (-6.922, 0.066, None),
    (-3.427, 0.573, (1.6355, 23.97)),
    (-6.851, 0.35, None),
    (2.889, 0.313, (1.713, 53.87)),  # 10
    (7.694, 1.019, None),
    (-1.525, 0.35, (1.5352, 56.12)),
    (-8.056, 0.35, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.14, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.28906, 2.038e-03, 1.1937e-02, -2.5775e-02, -1.9528e-03, 1.9262e-03, 1.1452e-02, -1.3775e-02),
    3: (232.32, -7.7511e-02, 1.0022e-01, -7.1425e-02, -3.4406e-02, 1.9866e-02, 1.1843e-02, -8.312e-03),
    4: (22.193, -1.1034e-01, 1.9052e-01, -9.4865e-02, -4.4491e-02, 1.9441e-02, 2.4907e-02, -1.036e-02),
    5: (4.2333, -6.2793e-02, 1.1939e-01, -5.2299e-02, -2.7428e-02, -8.5682e-03, 9.7476e-02, -7.0379e-02),
    6: (0.0, -7.1452e-02, -7.0859e-03, -2.4742e-02, -2.3265e-02, 5.3419e-02, 5.4912e-03, -1.2842e-02),
    7: (-67.504, -5.7828e-02, -1.7316e-02, 9.5155e-04, 1.1272e-02, -7.9788e-03, 8.4671e-03, -2.9243e-03),
    8: (-28.14, -7.7645e-02, 8.1057e-02, -1.6881e-02, -3.8783e-03, 1.3805e-03, -5.9326e-04, 2.7205e-05),
    9: (-15.725, -8.3036e-02, 5.6487e-02, -4.2166e-03, -2.3158e-03, -1.571e-04, 1.4986e-04, -7.2361e-06),
    10: (-0.20931, -5.0087e-02, -2.648e-03, -4.5649e-04, -1.1117e-03, 6.8539e-04, -1.5865e-04, 1.1411e-05),
    11: (0.0, 3.0699e-02, -3.4152e-02, 9.1321e-03, -1.508e-03, 1.576e-04, -1.0996e-05, 1.163e-07),
    12: (-1.2485, 2.5407e-02, -1.5231e-02, 5.8126e-03, -9.9346e-04, 8.9101e-05, -4.2404e-06, 9.1203e-08),
    13: (-16.063, 3.2485e-03, -9.2695e-03, 2.6643e-03, -5.0936e-04, 5.3418e-05, -2.674e-06, 6.199e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10156705B1/embodiment-2")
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
