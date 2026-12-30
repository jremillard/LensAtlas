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
    2: (0.0, -0.099322, 0.21958, -0.78548, 0.83313),
    3: (-3.2352, -0.13113, 0.057473, -0.038798, 0.014136),
    4: (12.4633, 0.017636, -0.053676, 0.034664, -0.0044294),
    5: (-8.4376, -0.065555, 0.045259, -0.024528, 0.0035103),
    6: (0.0, -0.15802, 0.1286, -0.039408, 0.0031658),
    7: (-2.5549, -0.032613, -0.020838, 0.023457, -0.0040787),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (-9.6637, 1.7096, 1.52542),
    (-0.707, 0.141, None),
    (-5.3549, 0.6, 1.70514),
    (0.9397, 0.5132, None),  # 5
    (8.2853, 1.0344, 1.58913),
    (-1.902, 0.5, None),
    (INF, 2.0, 1.51633),
    (INF, 0.3328, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7301712B2/example-3-lens-table-17")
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
