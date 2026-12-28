"""US11493730B2/example-5: camera lens, 17 elements, 24 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 24 / 1.4
HALF_FIELD = 42.03

ROWS = [  # radius, thickness, (index, Abbe number)
    (49.651, 2.3, (1.95375, 32.3)),  # 1
    (28.911, 5.86, None),
    (51.892, 2.0, (1.497, 81.5)),
    (25.028, 19.73, None),
    (75.177, 3.82, (1.963, 24.1)),  # 5
    (-158.59, 4.99, None),
    (129.634, 1.35, (1.58913, 61.1)),
    (38.445, 7.53, None),
    (-24.233, 1.35, (1.54814, 45.8)),
    (10583.932, 5.31, (1.816, 46.6)),  # 10
    (-30.697, 0.57, None),
    (280.77, 1.35, (1.963, 24.1)),
    (35.893, 7.05, (1.755, 52.3)),
    (-56.869, 0.5, None),
    (INF, 8.23, None),  # 15: stop
    (54.234, 2.08, (2.001, 29.1)),
    (120.611, 0.1, None),
    (45.879, 1.83, (1.883, 40.8)),
    (74.468, 2.16, None),
    (-216.115, 1.35, (1.84666, 23.8)),  # 20
    (47.915, 1.89, None),
    (64.453, 3.87, (1.755, 52.3)),
    (-49.06, 0.1, None),
    (1270.29, 1.35, (1.84666, 23.8)),
    (34.484, 3.55, None),  # 25
    (35.823, 5.16, (1.95906, 17.5)),
    (-76.181, 0.1, None),
    (-138.49, 1.35, (1.92286, 18.9)),
    (31.557, 0.1, None),
    (31.557, 2.99, (1.43875, 94.7)),  # 30
    (83.354, 2.92, None),
    (-1220.372, 1.35, (1.58913, 61.1)),
    (5062.602, 15.79, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 5.94965e-06, 5.83946e-09, -8.69553e-12),
    32: (0.0, -2.63191e-05, -2.5678e-08, -6.41782e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11493730B2/example-5")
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
