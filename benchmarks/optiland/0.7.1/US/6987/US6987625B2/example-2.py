"""Camera lens, 3 elements, 5.14 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-2.1462, 0.073620846, 0.018628327, 0.0, 0.0),
    2: (-0.0551, 0.050785078, -0.0064743745, 0.081375425, 0.0),
    3: (0.0, -0.041673942, 0.0, 0.0, 0.0),
    4: (-1.4748, 0.0025706647, 0.010262213, 0.0, 0.0),
    5: (0.0, -0.021213273, 0.0017673811, 0.0, 0.0),
    6: (0.0, -0.047189863, 0.0054889783, -0.00098844356, 4.1160933e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.508, 1.07, 1.525),  # 1
    (2.893, 0.67, None),
    (-3.569, 1.05, 1.525),
    (-1.66, 0.2, None),
    (-4.09, 0.7, 1.585),  # 5
    (8.372, 1.0, None),
    (INF, 0.5, 1.517),
    (INF, 0.6020894, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6987625B2/example-2")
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
