"""Camera lens, 4 elements, 4.65 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (84.3399, -0.073588, -0.026121, -0.069064, 0.0, 0.0),
    2: (0.27273, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.8031, 0.083941, 0.0071412, 0.0027702, 0.0, 0.0),
    4: (-87.9412, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-61.3808, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-3.09641, -0.046894, 0.024428, -0.0041873, 0.00019848, 2.373e-05),
    7: (2.91078, -0.037084, 0.0042812, -0.0011032, 0.0001301, -3.0742e-05),
    8: (-13.8677, -0.032755, 0.004261, -0.00043907, -7.2594e-06, 1.9929e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.958, 1.29, 1.5318),  # 1
    (-1.561, 0.68, None),
    (-0.936, 0.65, 1.583),
    (-3.276, 0.13, None),
    (-2.812, 1.06, 1.5318),  # 5
    (-1.418, 0.1, None),
    (5.234, 1.2, 1.5318),
    (2.997, 0.6, None),
    (INF, 0.47, 1.5488),
    (INF, 0.2, None),  # 10
    (INF, 0.3, 1.51633),
    (INF, 0.822, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7012765B2/example-6")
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
