"""US10203482B2/example-10: miniature camera lens, 6 elements, 3.87 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.87 / 2.25
HALF_FIELD = 38.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.255, None),  # 1: stop
    (1.449, 0.561, (1.5443, 55.86)),
    (6.921, 0.052, None),
    (5.94, 0.223, (1.6391, 23.25)),
    (2.447, 0.238, None),  # 5
    (4.064, 0.36, (1.5348, 55.66)),
    (9.057, 0.348, None),
    (-55.532, 0.32, (1.6391, 23.25)),
    (16.329, 0.208, None),
    (16.659, 0.488, (1.5348, 55.66)),  # 10
    (-1.458, 0.05, None),
    (-27.461, 0.55, (1.5348, 55.66)),
    (1.119, 0.3, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.59, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -8.459e-03, 3.763e-02, -1.617e-01, 2.492e-01, -1.719e-01, 0.0, 0.0),
    3: (0.0, -3.124e-01, 8.122e-01, -9.87e-01, 3.793e-01, 0.0, 0.0, 0.0),
    4: (0.0, -4.54e-01, 1.359e+00, -1.7e+00, 8.318e-01, -5.708e-02, 0.0, 0.0),
    5: (0.0, -2.715e-01, 8.932e-01, -1.136e+00, 8.266e-01, -2.327e-01, 0.0, 0.0),
    6: (0.0, -2.231e-01, 2.687e-01, -3.925e-01, 5.29e-01, -2.335e-01, 0.0, 0.0),
    7: (0.0, -1.256e-01, -2.083e-02, 9.294e-02, -8.488e-02, 7.342e-02, 0.0, 0.0),
    8: (0.0, -1.079e-01, -5.051e-02, 1.834e-01, -3.154e-01, 2.542e-01, -8.38e-02, 0.0),
    9: (0.0, -1.919e-01, 1.824e-01, -2.823e-01, 3.285e-01, -2.089e-01, 6.761e-02, -8.947e-03),
    10: (0.0, 7.893e-03, -2.672e-02, -2.118e-02, 7.638e-03, 0.0, 0.0, 0.0),
    11: (-10.01, 9.096e-02, -1.761e-02, -1.664e-02, -6.499e-03, 1.074e-02, -3.436e-03, 3.479e-04),
    12: (0.0, -1.493e-01, 3.817e-02, 2.212e-02, -1.328e-02, 2.522e-03, -1.659e-04, -4.711e-07),
    13: (-7.644, -1.185e-01, 6.793e-02, -3.208e-02, 9.915e-03, -1.866e-03, 1.92e-04, -8.201e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10203482B2/example-10")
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
