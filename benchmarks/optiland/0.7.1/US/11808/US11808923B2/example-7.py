"""US11808923B2/example-7: miniature camera lens, 7 elements, 7.52 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.52 / 2.6
HALF_FIELD = 38.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.305, 0.526, (1.5438, 55.57)),  # 1
    (-16.781, 0.021, None),
    (INF, 0.203, None),  # 3: stop
    (-6.885, 0.527, (1.5438, 55.57)),
    (-4.675, 0.018, None),  # 5
    (5.866, 0.409, (1.6349, 23.97)),
    (3.438, 0.378, None),
    (22.701, 0.675, (1.5438, 55.57)),
    (20.0, 1.004, None),
    (-3.416, 0.973, (1.5438, 55.57)),  # 10
    (-2.536, 0.02, None),
    (5.741, 1.503, (1.5438, 55.57)),
    (4.538, 1.124, None),
    (-45.2955, 1.118, (1.6142, 25.58)),
    (7.7347, 0.3, None),  # 15
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.82, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -9.203e-03, -2.696e-03, -2.373e-04, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, -6.526e-03, 1.268e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 9.043e-03, -1.742e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 9.874e-05, -1.023e-03, -1.017e-03, 2.804e-04, 0.0, 0.0, 0.0),
    6: (-30.56, -8.557e-03, -1.214e-03, -2.494e-05, 1.964e-04, 0.0, 0.0, 0.0),
    7: (-7.657, -3.065e-03, 1.216e-03, 1.572e-05, -1.073e-04, 5.115e-05, -3.527e-06, 0.0),
    8: (0.0, -1.207e-03, 2.024e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 3.404e-03, 8.983e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 1.715e-02, -8.771e-04, 6.933e-06, 0.0, 0.0, 0.0, 0.0),
    11: (-1.075, 4.304e-04, 4.437e-04, -7.997e-05, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -1.416e-02, 5.651e-04, -3.859e-05, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, -1.21e-02, 3.585e-04, -1.313e-05, -6.078e-08, 0.0, 0.0, 0.0),
    14: (0.0, -6.414e-03, 1.754e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, -8.982e-03, 2.93e-04, -3.262e-06, -1.744e-07, 5.456e-09, 1.177e-10, -4.877e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11808923B2/example-7")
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
