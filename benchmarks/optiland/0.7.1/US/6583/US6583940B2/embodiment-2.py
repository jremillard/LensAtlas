"""Projection lens, 9 elements, 10.6 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.53  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-0.8, -1.0852e-05, -1.5264e-08, -2.319e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (121.131, 3.3, 1.497),  # 1
    (22.354, 6.6, None),
    (31.402, 4.4, 1.493),
    (17.982, 45.3, None),
    (INF, 0.0, None),  # 5
    (26.817, 2.3, 1.618),
    (13.161, 2.0, None),
    (16.406, 3.2, 1.7552),
    (8954.958, 2.0, None),
    (INF, 5.0, None),  # 10
    (INF, 1.1, None),
    (-25.41, 2.3, 1.7552),
    (19.294, 6.5, 1.618),
    (-20.547, 0.67, None),
    (186.679, 1.7, 1.6815),  # 15
    (24.261, 3.5, None),
    (120.686, 4.8, 1.4931),
    (-29.273, 0.3, None),
    (29.605, 6.8, 1.4931),
    (-42.262, 3.0, None),  # 20
    (INF, 24.0, 1.5168),
    (INF, 3.2, None),
    (INF, 2.75, 1.47069),
    (INF, 2.104133, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6583940B2/embodiment-2")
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
