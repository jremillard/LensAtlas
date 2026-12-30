"""Near-infrared lens, 4 elements, 3.614 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.009547, -0.0309, -0.123, 0.12, -0.135),
    4: (-0.38324, 0.0, 0.0, 0.0, 0.0),
    5: (-0.17923, 0.0, 0.0, 0.0, 0.0),
    6: (3.536838, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 0.722, 0.0, 0.0, 0.0),
    8: (0.0, -1.04, 0.0, 0.0, 0.0),
    9: (0.0, 0.408, -1.76, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.3176, None),  # 1
    (1.052815, 0.52, 1.6175),
    (-50.0992, 0.04, None),
    (0.89579, 0.32, 1.6175),
    (0.513552, 0.801427, None),  # 5
    (-1.19688, 0.28, 1.6175),
    (0.445971, 0.184473, None),
    (1.020037, 0.4, 1.6175),
    (-0.62529, 0.1, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9864168B2/embodiment-5")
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
