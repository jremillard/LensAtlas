"""US10451839B2/embodiment-1: miniature camera lens, 6 elements, 4.137 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.137 / 2.2
HALF_FIELD = 42.935

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2, None),  # 1: stop
    (1.836, 0.652, (1.5439, 55.95)),
    (6.274, 0.055, None),
    (6.574, 0.208, (1.7174, 29.52)),
    (3.502, 0.319, None),  # 5
    (-35.4, 0.431, (1.5439, 55.95)),
    (-3.936, 0.348, None),
    (-5.813, 0.159, (1.7174, 29.52)),
    (-7.424, 0.36, None),
    (3.083, 0.426, (1.5352, 56.12)),  # 10
    (-52.834, 0.803, None),
    (-1.31, 0.216, (1.5352, 56.12)),
    (-8.389, 0.35, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.309, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.20295, 1.0844e-02, -3.5075e-03, -5.1225e-03, 1.2164e-02, -6.3072e-03, 2.5049e-03, -8.2974e-03),
    3: (17.721, -1.3694e-01, 1.0926e-01, -2.8209e-02, -3.1582e-02, 9.08e-03, 4.5109e-03, -8.2069e-03),
    4: (21.094, -1.6076e-01, 1.6551e-01, -6.1518e-02, -2.3028e-02, 1.107e-02, 1.1556e-02, -6.8498e-03),
    5: (5.5956, -4.8527e-02, 8.4054e-02, -2.5877e-02, 1.2354e-02, -4.007e-02, 4.0539e-02, -1.1513e-02),
    6: (0.0, -6.0776e-02, 1.1709e-03, 2.0636e-03, -9.2178e-03, 2.5554e-02, -2.9301e-02, 1.3016e-02),
    7: (1.5704, -7.1723e-02, -1.245e-02, 4.7644e-03, 2.2549e-03, -1.4154e-02, 9.2496e-03, -1.2809e-03),
    8: (-35.929, -1.2459e-01, 7.0319e-02, -1.4147e-02, -1.3676e-04, 2.5187e-03, -1.2678e-03, 1.6531e-04),
    9: (-4.3418, -1.2165e-01, 6.0971e-02, -7.8371e-04, -2.0931e-03, -3.263e-04, 1.0995e-04, -2.0394e-06),
    10: (-1.0747, -6.0352e-02, -4.7967e-04, -5.9672e-04, -9.5928e-04, 5.8599e-04, -1.8814e-04, 2.5136e-05),
    11: (-6885.7, 3.1894e-02, -3.2007e-02, 8.9949e-03, -1.5491e-03, 1.7854e-04, -1.5769e-05, 8.8594e-07),
    12: (-1.7105, 2.2115e-02, -1.5698e-02, 5.8181e-03, -9.8991e-04, 8.9761e-05, -4.2075e-06, 8.7549e-08),
    13: (-204.4, 4.649e-03, -8.405e-03, 2.6425e-03, -5.1204e-04, 5.2733e-05, -2.6553e-06, 5.9313e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10451839B2/embodiment-1")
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
