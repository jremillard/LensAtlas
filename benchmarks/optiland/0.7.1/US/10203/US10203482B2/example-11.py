"""US10203482B2/example-11: miniature camera lens, 6 elements, 3.87 mm, f/2.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.87 / 2.24
HALF_FIELD = 38.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.255, None),  # 1: stop
    (1.452, 0.558, (1.5443, 55.86)),
    (6.829, 0.054, None),
    (5.661, 0.223, (1.6391, 23.25)),
    (2.388, 0.237, None),  # 5
    (4.004, 0.363, (1.5348, 55.66)),
    (9.272, 0.356, None),
    (-25.515, 0.32, (1.6391, 23.25)),
    (26.636, 0.193, None),
    (27.731, 0.474, (1.5348, 55.66)),  # 10
    (-1.446, 0.05, None),
    (-415.425, 0.551, (1.5348, 55.66)),
    (1.094, 0.3, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.611, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -8.839e-03, 4.225e-02, -1.754e-01, 2.666e-01, -1.775e-01, 0.0, 0.0),
    3: (0.0, -3.026e-01, 7.503e-01, -8.651e-01, 3.09e-01, 0.0, 0.0, 0.0),
    4: (0.0, -4.602e-01, 1.325e+00, -1.595e+00, 7.499e-01, -4.687e-02, 0.0, 0.0),
    5: (0.0, -2.854e-01, 8.818e-01, -1.042e+00, 6.962e-01, -1.749e-01, 0.0, 0.0),
    6: (0.0, -2.248e-01, 2.401e-01, -3.28e-01, 4.804e-01, -2.219e-01, 0.0, 0.0),
    7: (0.0, -1.231e-01, -3.201e-02, 8.319e-02, -4.154e-02, 4.578e-02, 0.0, 0.0),
    8: (0.0, -9.911e-02, -3.002e-02, 1.033e-01, -2.049e-01, 1.905e-01, -6.974e-02, 0.0),
    9: (0.0, -1.954e-01, 2.214e-01, -3.637e-01, 4.193e-01, -2.617e-01, 8.264e-02, -1.056e-02),
    10: (0.0, 9.741e-03, -2.372e-02, -2.076e-02, 7.222e-03, 0.0, 0.0, 0.0),
    11: (-9.882, 9.921e-02, -1.971e-02, -1.598e-02, -6.482e-03, 1.069e-02, -3.455e-03, 3.528e-04),
    12: (0.0, -1.497e-01, 3.789e-02, 2.203e-02, -1.329e-02, 2.526e-03, -1.656e-04, -3.921e-07),
    13: (-7.391, -1.191e-01, 6.798e-02, -3.212e-02, 9.925e-03, -1.867e-03, 1.922e-04, -8.205e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10203482B2/example-11")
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
