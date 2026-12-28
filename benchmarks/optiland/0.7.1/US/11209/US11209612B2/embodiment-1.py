"""US11209612B2/embodiment-1: wide-angle lens, 6 elements, 3.072 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.072 / 2.1
HALF_FIELD = 46.57

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (5.398, 0.249, (1.5445, 55.99)),
    (-85.592, 0.082, None),
    (-6.709, 0.337, (1.5445, 55.99)),
    (-3.082, 0.03, None),  # 5
    (2.38, 0.3, (1.6613, 20.37)),
    (2.287, 0.396, None),
    (-5.407, 0.455, (1.5352, 56.09)),
    (-1.701, 0.282, None),
    (-0.748, 0.343, (1.6713, 19.24)),  # 10
    (-1.256, 0.076, None),
    (0.939, 0.724, (1.5352, 56.09)),
    (1.021, 1.067, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -9.3077e-02, 4.908e-02, -1.7365e-02, -4.999e-02, 4.5656e-02, -1.0329e-03, 0.0),
    3: (0.0, -5.3381e-02, 1.241e-01, 9.4035e-02, -1.8738e-01, 5.9782e-02, -1.2305e-02, 0.0),
    4: (0.0, 4.6785e-02, 9.6606e-03, -2.8129e-03, -1.2229e-02, 0.0, 0.0, 0.0),
    5: (0.0, -1.0571e-01, 7.2786e-02, -3.5759e-01, 6.3689e-01, -1.1674e-01, -7.2896e-01, 5.6265e-01),
    6: (-9.2951, -8.6469e-02, -7.7631e-02, 6.9722e-02, -2.8625e-01, 2.0359e-01, 8.6771e-01, -1.0864e+00),
    7: (-2.7898, -5.7776e-02, -1.0827e-01, 2.2664e-02, -1.1529e-01, 3.4022e-01, -3.641e-01, 1.1409e-01),
    8: (0.0, -9.9309e-02, 8.71e-02, 1.5457e-02, -3.9256e-02, -1.1761e-02, 4.9754e-02, 3.7119e-04),
    9: (0.87429, -6.1045e-02, 7.0508e-02, 1.4956e-02, -1.2e-02, -6.2599e-04, -3.7609e-03, 2.9684e-02),
    10: (-4.7347, -3.5695e-03, -1.1224e-02, -1.5932e-02, -6.9914e-03, -3.0483e-03, 6.8334e-03, -7.6643e-03),
    11: (-4.9576, 2.7707e-02, -7.4717e-03, -1.2328e-03, -1.4575e-03, -2.5418e-04, 2.0998e-04, 1.5524e-04),
    12: (-4.6631, -5.8865e-02, 4.0435e-03, 2.444e-04, 1.8033e-05, 2.6965e-06, -2.2966e-07, -1.172e-07),
    13: (-3.5652, -3.9891e-02, 5.2165e-03, -5.3783e-04, 1.3842e-05, 8.3354e-07, -7.4245e-09, -2.6575e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11209612B2/embodiment-1")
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
