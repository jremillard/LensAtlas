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
    10: (-0.006632, 3.45624e-07, -1.54678e-09, -3.86417e-12, 1.88441e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.06, 7.009, 1.816),  # 1
    (110.398, 2.112, 1.84457),
    (34.483, 0.327, None),
    (13.416, 2.341, 1.847),
    (9.962, 10.221, None),  # 5
    (-8.545, 1.867, 1.847),
    (-10.877, 0.389, None),
    (-86.883, 2.181, 1.84263),
    (138.52, 5.543, 1.81656),
    (-20.537, 27.627, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.148038, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-24")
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
