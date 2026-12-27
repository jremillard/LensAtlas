"""US9261675B2/example-4: miniature camera lens, 5 elements, 3.791 mm, f/2.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.791 / 2.24
HALF_FIELD = 37.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.18, None),  # 1: stop
    (1.569, 0.505, (1.544, 55.57)),
    (-7.068, 0.058, None),
    (-5.386, 0.241, (1.639, 23.25)),
    (4.948, 0.323, None),  # 5
    (3.62, 0.25, (1.639, 23.25)),
    (3.659, 0.472, None),
    (-2.046, 0.548, (1.535, 55.66)),
    (-0.744, 0.212, None),
    (-6.111, 0.378, (1.535, 55.66)),  # 10
    (1.162, 0.3, None),
    (INF, 0.21, (1.517, 64.17)),
    (INF, 0.951, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0959, -4.33e-02, 6.462e-02, -3.14e-01, 4.192e-01, -3.53e-01, 5.217e-02),
    3: (0.0, -9.415e-02, 5.67e-01, -1.889e+00, 3.555e+00, -3.839e+00, 1.659e+00),
    4: (0.0, -7.391e-02, 9.156e-01, -2.721e+00, 5.009e+00, -5.225e+00, 2.233e+00),
    5: (-7.413, -1.179e-01, 5.582e-01, -1.502e+00, 2.479e+00, -2.548e+00, 1.019e+00),
    6: (0.0, -3.72e-01, 1.398e-01, -7.17e-01, 1.349e+00, -1.258e+00, 4.887e-01),
    7: (0.0, -2.483e-01, 5.052e-02, -1.342e-01, 1.358e-01, 1.417e-02, 1.849e-02),
    8: (0.0, -5.176e-02, 1.977e-01, -1.098e-01, -1.428e-01, 2.116e-01, -7.832e-02),
    9: (-2.766, -1.136e-01, 9.118e-02, 9.735e-03, 1.726e-02, -2.703e-02, 6.288e-03),
    10: (0.0, -1.116e-02, -1.806e-02, 1.059e-02, -2.737e-03, 3.747e-04, -1.996e-05),
    11: (-11.16, -8.978e-02, 3.53e-02, -1.199e-02, 2.201e-03, -1.914e-04, 1.349e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9261675B2/example-4")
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
