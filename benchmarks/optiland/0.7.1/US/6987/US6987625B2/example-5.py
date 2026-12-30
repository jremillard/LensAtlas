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
    1: (-1.159, 0.045318641, 0.022694786, 0.0, 0.0),
    2: (4.7197, 0.03622459, -0.052219612, 0.096692741, 0.0),
    3: (0.0, -0.067798632, 0.0, 0.0, 0.0),
    4: (-0.9476, -0.0020856033, 0.0092372441, 0.0, 0.0),
    5: (0.0, 0.0014251256, 0.0008615364, 0.0, 0.0),
    6: (0.0, -0.018960241, -0.0027002193, 0.00083701156, -9.0957841e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.493, 1.1, 1.525),  # 1
    (2.636, 0.68, None),
    (-3.491, 1.1, 1.525),
    (-1.721, 0.29, None),
    (-4.311, 0.7, 1.585),  # 5
    (12.311, 0.9, None),
    (INF, 0.5, 1.517),
    (INF, 0.5952481, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6987625B2/example-5")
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
