"""US9753250B2/example-8: camera lens, 11 elements, 14.72 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 14.72 / 2.04
HALF_FIELD = 39.135

ROWS = [  # radius, thickness, (index, Abbe number)
    (24.057, 1.5, (1.603, 65.44)),  # 1
    (10.899, 7.7, None),
    (79.823, 2.5, (1.92286, 20.88)),
    (-22227.442, 0.01, (1.56384, 60.67)),
    (-22227.442, 1.2, (1.68893, 31.07)),  # 5
    (17.335, 11.08, None),
    (19.55, 5.0, (1.58313, 59.38)),
    (-18.708, 1.5, None),
    (INF, 3.2, None),  # 9: stop
    (-47.218, 1.1, (1.72916, 54.68)),  # 10
    (26.718, 4.34, None),
    (54.707, 4.0, (1.497, 81.54)),
    (-19.123, 0.4, None),
    (19.365, 5.0, (1.83481, 42.72)),
    (-37.144, 0.01, (1.56384, 60.67)),  # 15
    (-37.144, 1.2, (1.80518, 25.42)),
    (16.773, 2.13, None),
    (84.474, 2.5, (1.4971, 81.56)),
    (-130.934, 13.68, None),
    (INF, 2.5, (1.51633, 64.14)),  # 20
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -3.64437e-05, -7.01941e-08, 2.60726e-11),
    8: (0.0, 2.33565e-05, -1.07303e-08, 2.66387e-10),
    10: (0.0, 1.72953e-05, 0.0, 0.0),
    11: (0.0, 3.25926e-05, 0.0, 0.0),
    18: (0.0, -5.69194e-05, 3.41816e-07, -6.89837e-10),
    19: (0.0, -7.73276e-06, 4.3479e-07, 4.99868e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9753250B2/example-8")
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
