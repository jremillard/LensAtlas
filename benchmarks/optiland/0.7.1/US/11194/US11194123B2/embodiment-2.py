"""US11194123B2/embodiment-2: miniature camera lens, 7 elements, 6.454 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.454 / 1.9
HALF_FIELD = 31.545

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.226, None),  # 1: stop
    (2.825, 0.579, (1.5439, 55.95)),
    (4.368, 0.383, None),
    (3.561, 0.936, (1.5439, 55.95)),
    (-4.469, 0.055, None),  # 5
    (-5.318, 0.23, (1.9515, 29.83)),
    (13.868, 0.418, None),
    (22.948, 0.644, (1.651, 21.51)),
    (22.693, 0.65, None),
    (-4.674, 0.528, (1.9515, 29.83)),  # 10
    (-6.022, 0.035, None),
    (2.309, 1.313, (1.5672, 37.49)),
    (3.589, 1.006, None),
    (-7.371, 0.39, (1.5672, 37.49)),
    (7.371, 0.043, None),  # 15
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.623, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -9.0955e-03, -3.0685e-03, 1.1438e-03, -1.1606e-03, 2.3834e-04, 1.6979e-05, -1.0424e-05),
    3: (0.0, -3.0787e-02, -2.1104e-03, 1.133e-03, -7.8454e-04, 4.7647e-04, -1.0994e-04, 5.025e-06),
    4: (0.0, -2.7005e-02, -6.5932e-03, 1.6585e-03, 1.8404e-03, -3.8975e-04, -4.4535e-05, 1.292e-05),
    5: (0.0, -3.225e-03, -1.5909e-03, 6.318e-04, -4.3167e-05, 8.462e-05, 8.8359e-06, -5.054e-06),
    6: (0.0, -3.026e-03, 2.9414e-02, -2.5626e-02, 4.9609e-03, 1.9733e-03, -8.6561e-04, 8.9496e-05),
    7: (0.0, -1.9485e-02, 3.6322e-02, -2.6213e-02, 4.4716e-03, 2.2298e-03, -9.2663e-04, 9.6584e-05),
    8: (0.0, -4.2428e-02, 1.3034e-02, 8.6299e-03, -7.7774e-03, 2.4574e-03, -3.1544e-04, 6.6282e-06),
    9: (0.0, -8.1374e-03, -1.2548e-02, 1.5236e-02, -6.5925e-03, 1.6895e-03, -2.5821e-04, 1.6961e-05),
    10: (0.0, 1.0643e-01, -8.0188e-02, 3.8217e-02, -1.2285e-02, 2.464e-03, -2.7152e-04, 1.2286e-05),
    11: (0.0, 4.0583e-02, -3.5053e-02, 1.4709e-02, -4.0643e-03, 6.7563e-04, -5.8616e-05, 2.0161e-06),
    12: (-5.4231, -4.1684e-02, 7.9112e-03, -3.1895e-03, 1.0203e-03, -2.4268e-04, 3.4465e-05, -1.9758e-06),
    13: (0.0, -2.7499e-02, 1.3962e-03, 2.564e-04, -5.3045e-05, 2.4611e-06, 7.7456e-08, -8.1894e-09),
    14: (0.0, -2.9122e-02, 3.9742e-03, 1.0154e-03, -3.0444e-04, 3.2115e-05, -1.6091e-06, 3.1813e-08),
    15: (0.0, -3.4426e-02, 5.7813e-03, -5.4429e-04, 2.7727e-05, -1.0958e-06, 5.5786e-08, -1.597e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11194123B2/embodiment-2")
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
