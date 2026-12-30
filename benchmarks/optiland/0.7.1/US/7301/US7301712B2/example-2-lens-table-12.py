"""Telephoto lens, 3 elements, 3.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.6276, -0.18738, 0.19184, -0.89468, 0.7504),
    3: (-3.0386, -0.17124, -0.0014963, 0.024987, -0.042838),
    4: (0.0, 0.0059413, 0.015563, -0.0033203, 0.00016576),
    5: (-4.8199, 0.01538, 0.021836, -0.012885, 0.0031166),
    6: (0.0, -0.046658, 0.021561, -0.0043006, 0.00017143),
    7: (-57.2784, -0.032297, 0.014832, -0.0015028, -0.00016629),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (-4.4414, 1.0851, 1.52542),
    (-0.7656, 0.1025, None),
    (7.3594, 0.6, 1.58423),
    (0.8221, 0.8483, None),  # 5
    (3.51, 1.1893, 1.52542),
    (-5.2488, 0.5, None),
    (INF, 1.0, 1.51633),
    (INF, 0.1653, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7301712B2/example-2-lens-table-12")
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
