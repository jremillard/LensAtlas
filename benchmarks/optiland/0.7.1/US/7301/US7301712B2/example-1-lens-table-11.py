"""Miniature camera lens, 3 elements, 3.73 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (20.6298, -0.14605, 0.081598, -0.41554, 0.26589),
    3: (-3.0962, -0.14289, -0.014452, 0.035563, -0.033357),
    4: (0.0, -0.0038125, 0.017604, 0.020635, -0.012278),
    5: (-4.8586, 0.0047243, 0.014633, 0.0057255, -0.0044597),
    6: (0.0, -0.050546, 0.021779, -0.0060043, 0.0003638),
    7: (-27.4772, -0.01773, 0.0051424, -0.00025695, -0.00041667),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1696, None),  # 1
    (-11.0541, 1.1212, 1.52542),
    (-0.8354, 0.1144, None),
    (-20.1658, 0.6782, 1.58423),
    (0.8891, 0.5892, None),  # 5
    (3.2644, 1.1603, 1.52542),
    (-4.4171, 0.3, None),
    (INF, 2.0, 1.51633),
    (INF, 0.2469, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7301712B2/example-1-lens-table-11")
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
