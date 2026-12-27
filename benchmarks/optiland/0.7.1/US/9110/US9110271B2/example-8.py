"""US9110271B2/example-8: miniature camera lens, 7 elements, 6.781 mm, f/2.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.781 / 2.41
HALF_FIELD = 41.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.13, None),  # 1: stop
    (5.591, 0.683, (1.5438, 55.57)),
    (-9.809, 0.04, None),
    (5.913, 0.545, (1.6349, 23.97)),
    (3.081, 0.721, None),  # 5
    (-50.31, 1.051, (1.5438, 55.57)),
    (-5.0, 0.05, None),
    (10.044, 0.6, (1.6349, 23.97)),
    (6.265, 0.646, None),
    (-3.634, 1.187, (1.5438, 55.57)),  # 10
    (-1.933, 0.053, None),
    (12.725, 0.7, (1.6349, 23.97)),
    (5.078, 0.559, None),
    (6.6328, 1.048, (1.5438, 55.57)),
    (2.5287, 0.8, None),  # 15
    (INF, 0.3, (1.564, 51.3)),
    (INF, 0.651, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -4.481e-03, -2.518e-03, 6.727e-04, -2.386e-04, 0.0, 0.0, 0.0),
    3: (0.0, 5.909e-03, -2.178e-03, -5.293e-04, 3.757e-05, 0.0, 0.0, 0.0),
    4: (0.0, -7.624e-03, 5.403e-03, -1.979e-03, 2.468e-04, 0.0, 0.0, 0.0),
    5: (0.0, -2.388e-02, 7.201e-03, -1.836e-03, 1.481e-04, 0.0, 0.0, 0.0),
    6: (0.0, -1.587e-03, -2.098e-03, 4.72e-05, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 3.146e-03, -2.274e-03, -1.889e-05, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -1.446e-02, 7.969e-04, -1.764e-04, 1.096e-05, 0.0, 0.0, 0.0),
    9: (0.0, -1.687e-02, 1.362e-03, -1.744e-04, 1.325e-05, 0.0, 0.0, 0.0),
    10: (0.0, 1.502e-03, 2.005e-03, -3.06e-05, -4.709e-06, 0.0, 0.0, 0.0),
    11: (-2.635, -1.141e-02, 1.87e-03, 1.255e-04, -1.251e-05, -8.425e-07, 6.556e-08, 0.0),
    12: (0.0, -2.939e-04, -5.167e-04, 1.423e-05, -2.682e-06, 1.745e-07, 0.0, 0.0),
    13: (0.0, -6.354e-03, -1.23e-04, 7.868e-06, -2.382e-07, 2.18e-08, -7.869e-10, 0.0),
    14: (0.0, -1.42e-02, 5.713e-04, 6.648e-06, -9.358e-07, 1.327e-08, 2.601e-10, -5.51e-12),
    15: (-5.592, -8.556e-03, 5.076e-04, -2.127e-05, 5.086e-07, -6.517e-09, 5.919e-11, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9110271B2/example-8")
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
