"""Camera lens, 3 elements, 6.12 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (-0.9857, 0.02014431, 0.0090746559),
    2: (6.7169, 0.0097180732, 0.0082112836),
    3: (8.0272, -0.017627963, 0.0062161439),
    4: (-2.296, -0.03125705, 0.0023536937),
    5: (-0.6326, -0.0017943021, -0.0039646608),
    6: (0.0, -0.015153272, -0.00018413849),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.898, 1.25, 1.525),  # 1
    (4.753, 0.63, None),
    (-3.544, 1.77, 1.525),
    (-1.666, 0.59, None),
    (-1.932, 0.76, 1.585),  # 5
    (-12.54, 0.9, None),
    (INF, 0.5, 1.517),
    (INF, 0.6997583, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6987625B2/example-3")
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
