"""Miniature camera lens, 3 elements, 3.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (22.5176, -0.187, 0.28089, -1.1438, 0.92846),
    3: (-2.5781, -0.15623, -0.076367, 0.093334, -0.087816),
    4: (0.0, -0.0051907, 0.00088894, 0.017568, -0.0036261),
    5: (-5.2062, 0.0043573, 0.011495, -0.012427, 0.0049772),
    6: (0.0, -0.044377, 0.044915, -0.016658, 0.00087133),
    7: (-5.5015, -0.026667, 0.0051523, 0.0058435, -0.0021188),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (-4.2723, 0.9859, 1.52542),
    (-0.797, 0.2057, None),
    (-20.161, 0.6, 1.58423),
    (0.9497, 0.4803, None),  # 5
    (4.6739, 1.2757, 1.52542),
    (-2.3387, 1.0, None),
    (INF, 1.0, 1.51633),
    (INF, 0.143, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7301712B2/example-5-lens-table-19")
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
