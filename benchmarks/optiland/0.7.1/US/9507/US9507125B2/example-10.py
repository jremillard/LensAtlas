"""US9507125B2/example-10: miniature camera lens, 7 elements, 7.36 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.36 / 2.5
HALF_FIELD = 38.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.082, 0.546, (1.5438, 55.57)),  # 1
    (-40.974, 0.075, None),
    (INF, 0.16, None),  # 3: stop
    (-6.249, 0.441, (1.5438, 55.57)),
    (-6.657, 0.018, None),  # 5
    (4.596, 0.343, (1.6349, 23.97)),
    (2.641, 0.257, None),
    (5.491, 0.548, (1.5438, 55.57)),
    (-39.207, 1.047, None),
    (-2.412, 1.469, (1.5438, 55.57)),  # 10
    (-2.404, 0.02, None),
    (6.345, 1.568, (1.5438, 55.57)),
    (4.741, 1.186, None),
    (-5.6141, 0.794, (1.6142, 25.58)),
    (-65.3607, 0.25, None),  # 15
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.638, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -7.9e-03, -3.056e-03, -3.141e-04, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, -7.942e-03, 2.148e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 1.65e-02, 1.728e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 2.599e-03, -1.64e-03, -1.566e-03, 4.313e-04, 0.0, 0.0, 0.0),
    6: (-27.19, -1.253e-02, -2.547e-04, 3.48e-04, 8.883e-05, 0.0, 0.0, 0.0),
    7: (-7.225, -4.166e-03, 1.597e-03, 4.406e-04, -1.358e-04, 2.231e-05, -7.263e-07, 0.0),
    8: (0.0, -5.588e-03, 9.647e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 7.101e-03, 8.746e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 1.848e-02, -1.959e-03, 3.805e-04, 0.0, 0.0, 0.0, 0.0),
    11: (-0.7921, -2.652e-03, 5.219e-04, -1.145e-04, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -1.829e-02, 6.593e-04, -7.584e-05, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, -1.209e-02, 4.187e-04, -1.751e-05, 6.682e-08, 0.0, 0.0, 0.0),
    14: (0.0, 1.274e-03, 9.132e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, -4.969e-03, 1.683e-04, -4.212e-07, -1.586e-08, -1.086e-09, -1.717e-11, 2.057e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9507125B2/example-10")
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
