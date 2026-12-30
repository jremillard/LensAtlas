"""Small wide-angle lens, 3 elements, 1.04 mm, f/3.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.052  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.0553, -0.0009938, 0.00168, -0.0002128),
    2: (-0.7479, 0.2893, -0.2182, -0.02124, 0.01118),
    3: (-0.0703, 0.2037, -0.2505, 0.2143, -0.08986),
    6: (0.6717, -0.07013, 0.06535, -0.1073, 0.0),
    7: (-2.0091, -0.008487, 0.06794, -0.02812, 0.06274),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.683, 0.7, 1.5251),  # 1
    (0.793, 0.814, None),
    (1.329, 1.63, 1.6073),
    (1.652, 0.668, None),
    (INF, 0.5, None),  # 5
    (1.46, 2.347, 1.5251),
    (-0.716, 0.5, None),
    (INF, 0.3, 1.5163),
    (INF, 0.275, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7471465B2/example-19")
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
