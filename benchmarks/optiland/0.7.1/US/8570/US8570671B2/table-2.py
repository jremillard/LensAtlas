"""Camera lens, 7 elements, 16.11 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.81  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-2.0, 3.23e-05, 4.9e-07, -9.54e-09, 1.59e-10),
    11: (-0.59, 7.74e-05, -5.1e-07, 1.96e-09, 2.55e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (21.664, 1.2, 1.6023),  # 1
    (8.458, 2.55, None),
    (16.596, 1.0, 1.60757),
    (10.613, 4.63, None),
    (37.026, 2.74, 1.90366),  # 5
    (-57.551, 0.1, None),
    (14.1, 1.0, 1.84589),
    (10.552, 3.41, None),
    (INF, 1.6, None),
    (24.658, 4.3, 1.75552),  # 10
    (-12.868, 1.22, None),
    (-23.779, 0.7, 1.78191),
    (18.049, 2.01, None),
    (-292.39, 3.24, 1.62203),
    (-12.888, 19.92, None),  # 15
    (INF, 2.92, 1.5168),
    (INF, 0.5, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8570671B2/table-2")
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
