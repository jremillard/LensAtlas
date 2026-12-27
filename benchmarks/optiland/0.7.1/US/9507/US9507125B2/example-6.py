"""US9507125B2/example-6: miniature camera lens, 7 elements, 7.47 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.47 / 2.4
HALF_FIELD = 38.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.228, 0.485, (1.5438, 55.57)),  # 1
    (21.299, 0.185, None),
    (INF, 0.071, None),  # 3: stop
    (-17.571, 0.527, (1.5438, 55.57)),
    (-6.745, 0.018, None),  # 5
    (4.767, 0.453, (1.6349, 23.97)),
    (2.643, 0.312, None),
    (9.287, 0.552, (1.5438, 55.57)),
    (-11.453, 1.01, None),
    (-2.332, 1.363, (1.5438, 55.57)),  # 10
    (-2.306, 0.02, None),
    (6.453, 1.5, (1.5438, 55.57)),
    (4.512, 1.21, None),
    (-6.0891, 0.774, (1.6142, 25.58)),
    (-95.0, 0.3, None),  # 15
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.684, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -7.587e-03, -2.348e-03, -1.446e-04, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, -8.307e-03, 1.567e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 9.881e-03, 1.348e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 5.442e-03, -1.394e-03, -1.481e-03, 3.659e-04, 0.0, 0.0, 0.0),
    6: (-29.7, -1.009e-02, -3.885e-04, -1.77e-05, 1.067e-04, 0.0, 0.0, 0.0),
    7: (-7.426, -4.272e-03, 1.278e-03, 2.871e-04, -1.215e-04, 2.015e-05, -7.263e-07, 0.0),
    8: (0.0, -1.655e-03, 1.102e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 4.557e-03, 1.515e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 1.858e-02, -1.713e-03, 3.873e-04, 0.0, 0.0, 0.0, 0.0),
    11: (-0.8168, -2.357e-03, 5.729e-04, -1.264e-04, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -1.879e-02, 8.013e-04, -8.057e-05, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, -1.394e-02, 5.864e-04, -2.756e-05, 2.617e-07, 0.0, 0.0, 0.0),
    14: (0.0, -4.41e-05, 4.363e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, -5.882e-03, 2.12e-04, -1.138e-06, -2.542e-08, -5.281e-10, 2.265e-11, -1.851e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9507125B2/example-6")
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
