"""US11163139B2/embodiment-1: miniature camera lens, 6 elements, 3.358 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.358 / 2
HALF_FIELD = 41.28

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2, None),  # 1: stop
    (1.759, 0.589, (1.5467, 55.82)),
    (1.848, 0.055, None),
    (2.978, 0.21, (1.5467, 55.82)),
    (15.149, 0.256, None),  # 5
    (13.745, 0.418, (1.6686, 20.53)),
    (3.565, 0.142, None),
    (-6.728, 0.397, (1.7543, 44.94)),
    (-1.84, 0.514, None),
    (26.621, 0.707, (1.5467, 55.82)),  # 10
    (-11.373, 0.267, None),
    (4.262, 0.361, (1.5369, 55.69)),
    (1.819, 0.54, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.254, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-13.9, 5.08e-01, -1.36e+00, 2.65e+00, -2.6e+00, -6.53e-01, 5.65e+00, -8.62e+00, 7.13e+00, -2.7e+00),
    3: (-5.94, -2.43e-01, 8.93e-02, 9.57e-02, 5.91e-01, -1.48e+00, -6.17e-01, 7.35e-01, 6.09e-01, -1.14e-01),
    4: (-74.9, -2.81e-01, 2.47e-01, 8.23e-01, -1.32e+00, -4.04e+00, 1.98e+01, -3.73e+01, 3.28e+01, -1.15e+01),
    5: (-300.0, -2.43e-01, 9.71e-02, 1.67e+00, -4.02e+00, -5.91e+00, 5.34e+01, -1.16e+02, 1.12e+02, -4.18e+01),
    6: (-353.0, -5.16e-01, 3.71e-02, 2.72e+00, -1.19e+01, 2.41e+01, -1.42e+01, -3.23e+01, 5.99e+01, -2.88e+01),
    7: (6.22, -1.24e-01, -2.16e-01, 5.28e-01, -8.73e-01, 4.95e-01, 3.09e-01, -5.04e-01, 1.59e-01, 1.43e-02),
    8: (-295.0, 5.32e-02, -3.72e-02, 1.63e-02, 1.66e-02, -2.11e-02, -2.32e-02, 9.77e-03, 1.18e-02, -5.09e-03),
    9: (-16.0, -3.08e-01, 6.4e-01, -9.51e-01, 1e+00, -5.08e-01, -8.76e-03, 1.22e-01, -4.85e-02, 6.22e-03),
    10: (175.0, -3.43e-02, -6.77e-03, 7.53e-04, 1.61e-04, 4.53e-05, 4.31e-05, 1.32e-05, 9.11e-07, -1.78e-06),
    11: (-106.0, -1.07e-01, 4.67e-02, -1.15e-02, -5.36e-04, 3.92e-04, 5.18e-05, -1.1e-05, -1.51e-06, 4.92e-07),
    12: (-275.0, -3.39e-01, 2.07e-01, -6.3e-02, 9.78e-03, -2.03e-04, -2.2e-04, 4.32e-05, -3.57e-06, 1.05e-07),
    13: (-30.5, -1.14e-01, 5.17e-02, -1.32e-02, 2.05e-03, -6.26e-05, -3.57e-05, 3.9e-06, 1.79e-07, -2.99e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11163139B2/embodiment-1")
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
