"""US9110271B2/example-1: miniature camera lens, 7 elements, 6.76 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.76 / 2.4
HALF_FIELD = 41.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.15, None),  # 1: stop
    (5.902, 0.76, (1.5438, 55.57)),
    (-13.378, 0.04, None),
    (4.196, 0.576, (1.6142, 25.58)),
    (2.657, 0.692, None),  # 5
    (28.468, 1.381, (1.5438, 55.57)),
    (-5.0, 0.093, None),
    (-7.763, 0.7, (1.6142, 25.58)),
    (36.656, 0.389, None),
    (-4.775, 1.27, (1.5346, 56.16)),  # 10
    (-1.976, 0.053, None),
    (14.503, 0.79, (1.6142, 25.58)),
    (7.785, 0.402, None),
    (6.1147, 1.0, (1.5346, 56.16)),
    (2.1731, 0.8, None),  # 15
    (INF, 0.3, (1.564, 51.3)),
    (INF, 0.834, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 4.733e-04, -1.803e-04, -1.476e-04, 2.594e-05, 0.0, 0.0, 0.0),
    3: (0.0, 7.844e-03, 5.631e-04, -1.398e-03, 2.751e-04, 0.0, 0.0, 0.0),
    4: (0.0, -1.319e-02, 5.781e-03, -2.083e-03, 2.493e-04, 0.0, 0.0, 0.0),
    5: (0.0, -2.924e-02, 7.339e-03, -1.724e-03, 1.331e-04, 0.0, 0.0, 0.0),
    6: (0.0, -2.453e-03, -1.303e-03, 3.33e-04, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -1.052e-03, -1.235e-03, 7.037e-05, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -1.594e-02, 1.226e-03, 1.055e-04, -1.756e-05, 0.0, 0.0, 0.0),
    9: (0.0, -1.427e-02, 1.694e-03, -1.569e-04, 8.62e-06, 0.0, 0.0, 0.0),
    10: (0.0, 3.293e-03, 1.077e-03, -1.025e-04, 2.582e-06, 0.0, 0.0, 0.0),
    11: (-2.678, -8.922e-03, 1.393e-03, 9.563e-05, -1.118e-05, -6.577e-07, 6.246e-08, 0.0),
    12: (0.0, 7.763e-04, -4.5e-04, 2.34e-05, -2.545e-06, 1.037e-07, 0.0, 0.0),
    13: (0.0, -2.354e-03, -1.456e-04, 3.43e-06, -1.713e-07, 2.734e-08, -7.675e-10, 0.0),
    14: (0.0, -1.419e-02, 5.646e-04, 6.271e-06, -9.263e-07, 1.374e-08, 2.642e-10, -6.317e-12),
    15: (-4.569, -7.74e-03, 4.746e-04, -2e-05, 4.987e-07, -8.5e-09, 9.622e-11, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9110271B2/example-1")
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
