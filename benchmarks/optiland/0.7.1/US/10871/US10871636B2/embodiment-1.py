"""US10871636B2/embodiment-1: miniature camera lens, 6 elements, 3.534 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.534 / 2.2
HALF_FIELD = 39.21

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (1.798, 0.205, (1.671, 19.24)),
    (1.148, 0.059, None),
    (1.777, 0.272, (1.721, 34.71)),
    (4.112, 0.03, None),  # 5
    (2.282, 0.456, (1.545, 55.99)),
    (51.438, 0.564, None),
    (-7.482, 0.442, (1.535, 56.09)),
    (-2.255, 0.365, None),
    (-0.649, 0.213, (1.717, 29.52)),  # 10
    (-0.954, 0.03, None),
    (1.472, 0.932, (1.535, 56.09)),
    (1.469, 0.821, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.7173, -1.7645e-01, 2.2119e-01, -1.5105e-01, -2.1451e-02, 1.1127e-01, 1.3762e-01, -1.9456e-01),
    3: (-3.166, -1.8717e-01, 2.1969e-01, -5.2952e-02, -3.1274e-01, 1.7289e-01, 6.6484e-01, -6.0512e-01),
    4: (2.4032, -1.1914e-01, 1.1825e-01, -1.7649e-01, -8.4796e-02, -8.7722e-03, -6.506e-02, 2.3159e-02),
    5: (-111.06, 1.7117e-01, 3.0121e-02, 4.5702e-02, -6.965e-03, -3.2272e-01, -3.1706e-01, 5.5084e-01),
    6: (1.7308, -1.0127e-01, 2.5775e-01, -2.736e-01, -5.7635e-02, 1.0594e-01, 2.062e-01, -3.1589e-01),
    7: (120.0, -9.3839e-02, -1.9933e-02, -5.9439e-02, -4.9561e-02, 1.0058e-01, 7.4811e-02, -1.7321e-01),
    8: (-99.042, -1.2218e-01, -1.5502e-02, -1.1672e-02, -6.0766e-02, 3.2468e-02, 6.8803e-02, -4.7338e-02),
    9: (2.8729, -6.8843e-02, 1.6015e-02, -4.0383e-03, -1.4223e-02, 1.6505e-02, 1.8757e-02, -2.7364e-03),
    10: (-3.1929, -1.143e-01, -2.1045e-02, -1.8405e-02, 1.157e-02, 1.0048e-02, -1.7486e-03, -2.9274e-03),
    11: (-3.5118, -2.2103e-02, -1.7041e-02, 6.94e-03, 3.2361e-03, 1.3588e-03, 6.3065e-04, -3.1203e-04),
    12: (-11.941, -1.0459e-01, 1.6576e-02, 6.3614e-04, 1.6243e-05, -2.48e-05, -1.6377e-05, 2.7928e-06),
    13: (-4.8043, -5.282e-02, 1.1792e-02, -1.8918e-03, 1.2548e-04, 4.8514e-07, -6.2244e-07, 2.0243e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10871636B2/embodiment-1")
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
