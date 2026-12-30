"""Scanner reading lens, 6 elements, 43 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.016895, 7.2244e-06, -4.25001e-08, 1.83357e-10, -9.1072e-13),
    8: (3.453284, -6.1615e-07, -1.02581e-08, -9.20626e-11, 8.4901e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.721, 7.033, 1.816),  # 1
    (123.644, 2.248, 1.84666),
    (37.921, 0.1, None),
    (13.27, 2.528, 1.84666),
    (9.777, 10.14, None),  # 5
    (-9.972, 2.277, 1.84666),
    (-13.597, 0.163, None),
    (-99.449, 2.432, 1.84666),
    (212.254, 5.753, 1.816),
    (-20.142, 28.832, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 0.006094919, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-82")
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
