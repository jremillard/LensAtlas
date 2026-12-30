"""Wide-angle lens, 17 elements, 9.6 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.48  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.5636, 7.8427e-06, -5.7179e-08, -1.7445e-10, 4.1395e-13),
    5: (-1.5636, 7.8427e-06, -5.7179e-08, -1.7445e-10, 4.1395e-13),
    8: (-3.4604, -6.0804e-05, -3.8043e-08, -8.5317e-10, 6.4739e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (46.0209, 3.0, 1.83481),  # 1
    (29.8742, 6.55, None),
    (33.4995, 2.47, 1.74443),
    (13.7722, 0.03, 1.6935),
    (13.7722, 8.5, None),  # 5
    (163.1457, 2.0, 1.603),
    (23.1139, 4.87, None),
    (37.1136, 0.5, 1.55389),
    (181.7413, 1.8, 1.7725),
    (22.7507, 6.91, None),  # 10
    (25.4702, 1.8, 1.83481),
    (11.7615, 9.47, 1.6398),
    (-33.1129, 2.05, None),
    (-71.1891, 1.31, 1.83481),
    (10.6009, 4.79, 1.6398),  # 15
    (-62.1288, 2.5, None),
    (INF, 2.5, None),
    (54.8944, 4.07, 1.57501),
    (-13.6904, 2.0, 1.83481),
    (37.498, 0.53, None),  # 20
    (34.5873, 4.28, 1.5168),
    (-14.2889, 3.5, None),
    (-58.2123, 0.8, 1.83481),
    (29.3607, 4.99, 1.49782),
    (-24.8031, 0.1, None),  # 25
    (52.2185, 7.0, 1.49782),
    (-16.1773, 1.0, 1.834),
    (-25.2494, 39.58, None),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7365916B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
