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
    4: (-0.006985, -8.70244e-07, 6.70807e-09, 8.1427e-11, -2.27282e-12),
    6: (0.003408, -5.39522e-06, 1.33757e-08, -7.73716e-10, -7.6843e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.189, 7.127, 1.816),  # 1
    (107.801, 2.314, 1.84666),
    (35.85, 0.241, None),
    (13.549, 2.336, 1.84666),
    (9.982, 10.076, None),  # 5
    (-9.059, 1.987, 1.84666),
    (-11.704, 0.303, None),
    (-85.839, 2.264, 1.84666),
    (199.991, 5.6, 1.816),
    (-20.392, 27.402, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.144355, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-55")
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
