"""Small fisheye lens, 5 elements, 0.63 mm, f/2.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.032  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (12.9992, 0.006383, -4.78e-05, -1.819e-06, 1.851e-07),
    4: (-2.5949, -0.01854, 0.008039, 0.002587, -4.816e-06),
    6: (-2.1167, -0.03109, -0.006505, 0.002853, 0.0002888),
    9: (-0.9364, -0.1389, 0.6319, -2.018, 0.0),
    10: (-1.8055, 0.2314, -0.3721, 0.6687, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (13.873, 0.8, 1.5251),  # 1
    (26.999, 2.216, None),
    (49.391, 0.6, 1.5251),
    (1.572, 0.948, None),
    (-4.553, 0.7, 1.5251),  # 5
    (1.648, 0.1, None),
    (2.629, 3.0, 1.9068),
    (3.738, 0.1, None),
    (0.966, 2.0, 1.5891),
    (-0.809, 0.5, None),  # 10
    (INF, 0.3, 1.5163),
    (INF, 0.275, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7471465B2/example-6")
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
