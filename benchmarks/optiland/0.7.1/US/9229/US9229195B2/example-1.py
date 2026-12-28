"""US9229195B2/example-1: miniature camera lens, 5 elements, 2.86 mm, f/2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.86 / 2.42
HALF_FIELD = 44.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.03, None),  # 1: stop
    (5.376, 0.743, (1.544, 55.57)),
    (-1.264, 0.026, None),
    (8.22, 0.28, (1.635, 23.91)),
    (1.701, 0.573, None),  # 5
    (-1.547, 0.661, (1.544, 55.57)),
    (-0.83, 0.025, None),
    (6.315, 0.319, (1.535, 56.16)),
    (106.964, 0.066, None),
    (45.54, 0.412, (1.535, 56.16)),  # 10
    (1.12, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.637, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -5.481e-02, -6.553e-01, 1.673e+00, -2.072e+00, 0.0, 0.0, 0.0),
    3: (-10.67, -5.007e-01, 7.506e-01, -1.373e+00, 1.824e+00, -1.175e+00, 0.0, 0.0),
    4: (0.0, -1.097e-01, -5.797e-02, 3.75e-01, -2.876e-01, 4.022e-02, 0.0, 0.0),
    5: (-9.535, 2.929e-03, 4.613e-02, -1.081e-01, 1.273e-01, -5.342e-02, -6.225e-03, 0.0),
    6: (0.3921, 6.196e-02, -8.947e-02, 4.402e-01, -1.945e-01, -2.097e-01, 2.235e-01, -6.217e-02),
    7: (-4.229, -5.872e-01, 9.53e-01, -1.268e+00, 1.194e+00, -5.571e-01, 9.953e-02, 0.0),
    8: (1.637, -2.174e-01, 1.351e-01, -3.458e-02, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -4.283e-02, 2.51e-02, -5.584e-03, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -3.089e-02, 3.83e-03, -2.637e-04, 0.0, 0.0, 0.0, 0.0),
    11: (-4.975, -1.263e-01, 8.044e-02, -4.52e-02, 1.792e-02, -4.491e-03, 6.06e-04, -3.31e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9229195B2/example-1")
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
