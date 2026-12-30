"""Camera lens, 9 elements, 17.5 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.87  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.347, 4.05e-05, 8.163e-07, -6.62e-10, 2.008e-10, 0.0),
    17: (0.0, 8.836e-05, -1.803e-07, 1.093e-08, -1.094e-10, 4.348e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (17.74, 0.9, 1.4875),  # 1
    (8.08, 5.4, None),
    (-18.54, 0.8, 1.72),
    (-121.68, 0.1, None),
    (25.25, 3.0, 1.883),  # 5
    (-19.77, 0.2, None),
    (-17.74, 0.8, 1.8467),
    (-32.72, 2.2, None),
    (INF, 4.44, None),
    (20.5, 4.3, 1.883),  # 10
    (-13.27, 0.8, 1.6129),
    (32.41, 3.2, None),
    (-12.68, 0.8, 1.8467),
    (48.44, 3.4, 1.883),
    (-22.19, 0.1, None),  # 15
    (-166.28, 2.1, 1.854),
    (-26.3, 13.07, None),
    (INF, 2.5, 1.5168),
    (INF, 0.464918, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8526128B2/example-7")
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
