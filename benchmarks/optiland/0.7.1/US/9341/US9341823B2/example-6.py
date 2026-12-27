"""US9341823B2/example-6: miniature camera lens, 5 elements, 2.925 mm, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.925 / 2.44
HALF_FIELD = 37.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.165, None),  # 1: stop
    (0.999, 0.447, (1.544, 55.57)),
    (30.714, 0.04, None),
    (-6.554, 0.21, (1.639, 23.25)),
    (5.101, 0.317, None),  # 5
    (-7.995, 0.25, (1.535, 55.66)),
    (-12.724, 0.26, None),
    (-2.62, 0.31, (1.639, 23.25)),
    (-4.159, 0.053, None),
    (1.137, 0.534, (1.535, 55.66)),  # 10
    (0.971, 0.4, None),
    (INF, 0.175, (1.517, 64.2)),
    (INF, 0.316, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -5.586e-02, 2.632e-01, -1.776e+00, 3.751e+00, -3.968e+00, -4.355e+00, 0.0),
    3: (0.0, -1.468e-02, -2.013e+00, 1.207e+01, -4.162e+01, 6.01e+01, -2.533e+01, 0.0),
    4: (-375.5, 8.236e-02, -1.193e+00, 1.106e+01, -4.155e+01, 6.387e+01, -2.31e+01, 0.0),
    5: (62.97, 2.014e-01, 8.272e-01, -3.188e+00, 1.229e+01, -3.111e+01, 3.811e+01, 0.0),
    6: (0.0, -2.249e-01, -6.967e-02, -1.043e+01, 7.812e+01, -2.544e+02, 3.999e+02, -2.538e+02),
    7: (0.0, 2.354e-01, -2.464e+00, 3.428e+00, 5.669e+00, -2.508e+01, 3.182e+01, -1.415e+01),
    8: (-2.945, 1.493e+00, -5.26e+00, 1.06e+01, -1.628e+01, 1.683e+01, -1.03e+01, 2.745e+00),
    9: (4.49, 8.28e-01, -2.046e+00, 2.379e+00, -1.758e+00, 7.894e-01, -1.799e-01, 1.284e-02),
    10: (-3.224, -6.694e-01, 4.487e-01, -1.86e-01, 9.488e-02, -4.493e-02, 1.166e-02, -1.184e-03),
    11: (-4.798, -3.587e-01, 2.817e-01, -1.99e-01, 1.108e-01, -4.086e-02, 8.234e-03, -6.689e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9341823B2/example-6")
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
