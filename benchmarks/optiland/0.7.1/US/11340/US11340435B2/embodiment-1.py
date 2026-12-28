"""US11340435B2/embodiment-1: miniature camera lens, 6 elements, 3.5 mm, f/1.8. Optiland 0.7.1.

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
    (INF, -0.316, None),  # 1: stop
    (1.71, 0.473, (1.5445, 55.99)),
    (3.784, 0.066, None),
    (2.348, 0.255, (1.6614, 20.41)),
    (2.092, 0.356, None),  # 5
    (26.16, 0.512, (1.5445, 55.99)),
    (-50.084, 0.154, None),
    (5.367, 0.27, (1.6355, 23.97)),
    (2.739, 0.101, None),
    (12.366, 1.048, (1.5445, 55.99)),  # 10
    (-1.074, 0.295, None),
    (-14.817, 0.493, (1.5352, 56.12)),
    (1.117, 0.555, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.152, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.61728, -5.1971e-03, 1.8242e-03, 1.3798e-02, -2.2711e-02, 1.6659e-02, 0.0, 0.0),
    3: (-20.605, -1.867e-01, 3.9065e-01, -4.4887e-01, 3.1429e-01, -9.7879e-02, 0.0, 0.0),
    4: (1.656, -3.2453e-01, 3.5667e-01, -2.0265e-01, -7.8543e-02, 1.7557e-01, -8.0732e-02, 0.0),
    5: (0.034354, -1.1889e-01, 4.8947e-02, 2.4408e-01, -5.1468e-01, 4.3243e-01, -1.3885e-01, 0.0),
    6: (73.267, -5.2285e-02, -2.0239e-02, -7.2382e-02, 1.1307e-01, -1.1172e-01, 0.0, 0.0),
    7: (69.332, -8.0194e-02, -1.6616e-01, 4.4568e-01, -9.1185e-01, 1.0012e+00, -5.8285e-01, 1.4227e-01),
    8: (7.1627, -2.3253e-01, -1.1301e-01, 3.6472e-01, -6.0953e-01, 4.5498e-01, -1.1475e-01, 0.0),
    9: (-14.634, -1.2946e-01, -7.5131e-03, 6.3532e-02, -1.0188e-01, 7.1787e-02, -2.0785e-02, 1.9986e-03),
    10: (-90.0, -4.1659e-02, 1.3571e-02, -2.5521e-02, 2.2023e-02, -7.06e-03, 7.7105e-04, 0.0),
    11: (-5.0525, -2.2463e-01, 2.6486e-01, -2.5647e-01, 1.626e-01, -5.5498e-02, 9.4686e-03, -6.4116e-04),
    12: (23.131, -1.5205e-01, 6.8315e-02, -2.364e-02, 7.9574e-03, -1.7197e-03, 1.9139e-04, -8.4498e-06),
    13: (-5.5126, -7.9119e-02, 3.7502e-02, -1.2643e-02, 2.7103e-03, -3.5787e-04, 2.6268e-05, -8.1035e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11340435B2/embodiment-1")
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
