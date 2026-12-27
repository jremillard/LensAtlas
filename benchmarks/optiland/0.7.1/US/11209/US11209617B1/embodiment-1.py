"""US11209617B1/embodiment-1: miniature camera lens, 6 elements, 5.462 mm, f/1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.462 / 1.89
HALF_FIELD = 39.32

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.618, None),  # 1: stop
    (1.957, 0.842, (1.5444, 55.82)),
    (8.052, 0.125, None),
    (5.701, 0.25, (1.67, 19.39)),
    (3.143, 0.417, None),  # 5
    (17.074, 0.4, (1.5844, 28.22)),
    (12.36, 0.096, None),
    (10.857, 0.4, (1.6359, 23.82)),
    (13.408, 0.364, None),
    (14.681, 1.426, (1.5444, 55.82)),  # 10
    (-3.389, 0.562, None),
    (-6.158, 0.6, (1.5346, 55.69)),
    (2.787, 0.46, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.344, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.7613, 6.4835e-03, 5.0403e-02, -1.2852e-01, 1.9612e-01, -1.8124e-01, 1.0458e-01, -3.6965e-02, 7.3769e-03, -6.4093e-04),
    3: (0.0, -5.4213e-02, 1.3288e-01, -2.9762e-01, 4.9211e-01, -5.3616e-01, 3.756e-01, -1.6313e-01, 4.0051e-02, -4.2623e-03),
    4: (0.0, -8.0904e-02, 1.4539e-01, -2.4817e-01, 4.3329e-01, -5.3502e-01, 4.2641e-01, -2.0957e-01, 5.8012e-02, -6.9673e-03),
    5: (0.0, -4.4971e-02, 1.304e-01, -3.0363e-01, 6.8215e-01, -9.6524e-01, 8.5619e-01, -4.6949e-01, 1.4976e-01, -2.1591e-02),
    6: (0.0, -6.1715e-02, 1.0405e-01, -3.0885e-01, 5.9097e-01, -7.4543e-01, 6.0056e-01, -2.8863e-01, 7.3673e-02, -7.2442e-03),
    7: (0.0, -1.4253e-01, 2.0513e-01, -3.5878e-01, 4.2234e-01, -3.4123e-01, 1.9059e-01, -6.566e-02, 1.1447e-02, -6.3277e-04),
    8: (0.0, -1.618e-01, 2.0307e-01, -2.6362e-01, 2.5412e-01, -1.7624e-01, 9.766e-02, -4.0006e-02, 9.772e-03, -1.0175e-03),
    9: (0.0, -8.4678e-02, 6.0692e-02, -2.9842e-02, 8.0705e-03, 3.3159e-03, -3.4931e-03, 1.1105e-03, -1.557e-04, 7.9537e-06),
    10: (0.0, -3.0889e-02, 8.6058e-03, -6.472e-04, -1.7631e-03, 1.4158e-03, -4.9308e-04, 8.9973e-05, -8.4724e-06, 3.2664e-07),
    11: (0.0, 1.1654e-02, -5.0482e-03, 9.3882e-04, 5.7135e-04, -5.0386e-04, 1.6357e-04, -2.6458e-05, 2.1342e-06, -6.8876e-08),
    12: (-1.0, -7.9775e-02, 2.35e-02, -6.5425e-03, 2.271e-03, -8.069e-04, 1.9181e-04, -2.5707e-05, 1.7746e-06, -4.9434e-08),
    13: (-9.4543, -4.2813e-02, 1.334e-02, -3.2194e-03, 5.5331e-04, -6.8569e-05, 5.9537e-06, -3.3952e-07, 1.1312e-08, -1.655e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11209617B1/embodiment-1")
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
