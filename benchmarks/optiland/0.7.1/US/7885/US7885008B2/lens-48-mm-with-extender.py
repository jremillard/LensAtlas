"""Cinema projection lens, 60 mm, with focal length extender. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 5e-08, -1.5e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (120.648, 7.55, 1.7552),  # 1
    (91.484, 10.0, None),
    (313.438, 6.0, 1.4339),
    (74.331, 25.0, None),
    (-1689.208, 6.0, 1.4339),  # 5
    (72.538, 37.0, None),
    (-346.584, 25.0, 1.4875),
    (-77.586, 16.377, None),
    (45.62, 5.3, 1.4339),
    (45.62, 5.0, None),  # 10
    (64.828, 7.45, 1.5584),
    (155.028, 25.757, None),
    (82.972, 5.72, 1.4339),
    (31.829, 10.0, None),
    (-1090.064, 2.5, 1.5168),  # 15
    (102.356, 0.1, None),
    (46.064, 8.9, 1.6201),
    (-117.272, 11.667, None),
    (-71.852, 2.887, 1.8467),
    (57.079, 1.995, None),  # 20
    (72.646, 9.251, 1.8467),
    (-61.08, 2.5, 1.835),
    (-5401.582, 23.08, None),
    (460.206, 20.57, 1.5691),
    (-41.253, 17.34, 1.6134),  # 25
    (-66.405, 9.269, None),
    (-1689.208, 4.94, 1.6134),
    (53.566, 4.95, None),
    (61.547, 11.7, 1.4339),
    (-160.546, 0.12, None),  # 30
    (102.632, 7.7, 1.4339),
    (-638.036, 12.0, None),
    (INF, 116.5, 1.5168),
    (INF, 3.0, 1.5085),
    (INF, 4.8107, None),  # 35
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7885008B2/lens-48-mm-with-extender")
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
