"""Camera lens, 3 elements, 26 mm, f/4.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.01337, -0.000225363, 4.76856e-06, -4.86722e-07, 5.65252e-09),
    5: (0.0, 0.000254474, 9.46543e-07, 3.10749e-08, 0.0),
    6: (-1.14036, -0.000101397, 3.1276e-06, -8.63365e-08, 5.98031e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.467, 2.16, 1.492),  # 1
    (9.984, 1.59, None),
    (INF, 3.0, None),
    (32.769, 4.71, 1.492),
    (-8.301, 3.74, None),  # 5
    (-7.585, 1.7, 1.492),
    (510.664, 12.01543, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7110189B2/example-22")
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
