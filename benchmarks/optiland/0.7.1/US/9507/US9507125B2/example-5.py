"""US9507125B2/example-5: miniature camera lens, 7 elements, 7.468 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.468 / 2.6
HALF_FIELD = 38.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.438, 0.583, (1.5438, 55.57)),  # 1
    (-81.371, 0.078, None),
    (INF, 0.181, None),  # 3: stop
    (-8.429, 0.471, (1.5438, 55.57)),
    (-6.404, 0.018, None),  # 5
    (4.954, 0.457, (1.6349, 23.97)),
    (2.639, 0.326, None),
    (7.86, 0.608, (1.5438, 55.57)),
    (-13.1, 1.013, None),
    (-2.514, 1.211, (1.5438, 55.57)),  # 10
    (-2.409, 0.018, None),
    (6.622, 1.401, (1.5438, 55.57)),
    (4.469, 0.998, None),
    (-18.3113, 1.067, (1.5438, 55.57)),
    (9.054, 0.3, None),  # 15
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.722, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -5.673e-03, -1.785e-03, -1.141e-04, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, -6.387e-03, 6.113e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 7.637e-03, -1.213e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 1.841e-03, -1.413e-03, -1.383e-03, 3.647e-04, 0.0, 0.0, 0.0),
    6: (-31.07, -8.302e-03, -2.961e-04, 2.601e-04, 1.128e-04, 0.0, 0.0, 0.0),
    7: (-6.796, -1.43e-03, 1.611e-03, 6.243e-05, -9.977e-05, 4.021e-05, -3.481e-06, 0.0),
    8: (0.0, -9.968e-04, 1.488e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 4.1e-03, 1.709e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 1.785e-02, -7.718e-04, 5.114e-05, 0.0, 0.0, 0.0, 0.0),
    11: (-0.9697, -4.443e-04, 2.441e-04, -1.432e-04, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -1.662e-02, 4.257e-04, -7.566e-05, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, -1.31e-02, 3.605e-04, -1.398e-05, -8.723e-09, 0.0, 0.0, 0.0),
    14: (0.0, -5.71e-03, 1.947e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, -9.278e-03, 3.01e-04, -3.688e-06, -7.926e-08, 4.322e-09, 4.944e-11, -3.757e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9507125B2/example-5")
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
