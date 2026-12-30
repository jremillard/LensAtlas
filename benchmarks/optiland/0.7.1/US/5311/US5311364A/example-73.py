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
    7: (-0.003578, 2.24682e-06, -3.61065e-09, 8.83588e-11, 4.11251e-13),
    10: (-0.004164, 1.63465e-07, -3.85131e-10, 4.62027e-12, 1.98425e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.124, 7.056, 1.816),  # 1
    (109.004, 2.189, 1.84666),
    (34.942, 0.365, None),
    (13.21, 2.334, 1.84666),
    (9.85, 10.278, None),  # 5
    (-8.787, 1.918, 1.84666),
    (-11.275, 0.448, None),
    (-86.248, 2.295, 1.84666),
    (182.973, 5.649, 1.816),
    (-20.402, 27.099, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.163077, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-73")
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
