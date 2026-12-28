"""US9223062B2/example-5: miniature camera lens, 4 elements, 2.88 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.88 / 2.2
HALF_FIELD = 38.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.1, None),  # 1: stop
    (1.455, 0.61, (1.5438, 55.57)),
    (-4.328, 0.031, None),
    (-9.705, 0.3, (1.6142, 25.58)),
    (2.871, 0.437, None),  # 5
    (-3.165, 0.888, (1.5346, 56.16)),
    (-0.678, 0.03, None),
    (4.064, 0.422, (1.5346, 56.16)),
    (0.596, 0.4, None),
    (INF, 0.21, (1.5168, 64.2)),  # 10
    (INF, 0.472, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.157, -6.351e-02, -4.379e-02, -2.378e-01, 4.615e-01, -6.83e-01, 0.0, 0.0),
    3: (0.0, 4.848e-01, -2.684e+00, 5.826e+00, -6.834e+00, 3.224e+00, 0.0, 0.0),
    4: (0.0, 5.703e-01, -2.792e+00, 5.872e+00, -6.501e+00, 3.138e+00, 0.0, 0.0),
    5: (1.36, 2.537e-01, -5.809e-01, 9.179e-01, -6.186e-01, 2.143e-01, 0.0, 0.0),
    6: (0.7227, 1.181e-01, -3.648e-01, 6.721e-01, -1.175e+00, 1.604e+00, -1.283e+00, 4.503e-01),
    7: (-4.253, -1.972e-01, 8.729e-02, -6.462e-03, 6.426e-03, -5.422e-02, 7.625e-02, -2.608e-02),
    8: (0.0, -3.183e-01, 1.132e-01, 6.646e-03, -5.149e-03, -2.787e-03, 1.372e-03, -1.617e-04),
    9: (-4.978, -1.654e-01, 1.035e-01, -5.109e-02, 1.654e-02, -3.221e-03, 3.157e-04, -9.87e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9223062B2/example-5")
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
