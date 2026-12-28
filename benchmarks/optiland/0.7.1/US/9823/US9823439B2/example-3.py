"""US9823439B2/example-3: miniature camera lens, 5 elements, 4.116 mm, f/1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.116 / 1.89
HALF_FIELD = 35.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.355, None),  # 1: stop
    (1.761, 0.672, (1.5438, 55.57)),
    (-23.473, 0.072, None),
    (12.642, 0.264, (1.6349, 23.97)),
    (2.244, 0.363, None),  # 5
    (5.145, 0.679, (1.5346, 56.16)),
    (11.921, 0.486, None),
    (-11.0, 0.517, (1.5438, 55.57)),
    (-1.299, 0.337, None),
    (-5.6, 0.416, (1.5346, 56.16)),  # 10
    (1.484, 0.227, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.695, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.7054, -8.459e-03, -1.35e-02, -4.763e-03, -1.297e-03, 1.951e-02, -1.568e-02),
    3: (0.0, -7.177e-02, 3.202e-01, -6.204e-01, 8.088e-01, -6.098e-01, 1.774e-01),
    4: (0.0, -2.307e-01, 6.381e-01, -9.93e-01, 1.101e+00, -7.857e-01, 2.355e-01),
    5: (-9.53, -1.142e-01, 3.343e-01, -3.53e-01, 2.676e-01, -1.589e-01, 5.025e-02),
    6: (16.71, -1.525e-01, 4.911e-02, -5.117e-02, 6.746e-02, -2.733e-02, 0.0),
    7: (0.0, -7.901e-02, 1.855e-03, -1.749e-02, 1.546e-02, 0.0, 0.0),
    8: (0.0, 2.852e-02, -1.802e-03, -2.316e-02, 7.417e-03, -1.358e-03, 0.0),
    9: (-4.989, -1.791e-02, 5.383e-02, -2.953e-02, 4.94e-03, -2.359e-04, 0.0),
    10: (0.0, -8.61e-02, 1.479e-02, 2.929e-03, -7.563e-04, 4.008e-05, 0.0),
    11: (-9.19, -7.708e-02, 2.425e-02, -6.025e-03, 8.001e-04, -5.848e-05, 2.362e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9823439B2/example-3")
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
