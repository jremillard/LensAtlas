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
    7: (-0.037968, 9.25355e-06, -1.74783e-08, 6.62639e-10, -8.97527e-12),
    10: (-0.007783, 4.07081e-07, -3.64396e-09, 6.1632e-11, 1.1753e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (20.066, 6.798, 1.816),  # 1
    (143.122, 1.952, 1.83028),
    (38.755, 0.1, None),
    (13.442, 2.694, 1.847),
    (9.829, 10.377, None),  # 5
    (-10.769, 2.45, 1.847),
    (-15.223, 0.1, None),
    (-99.397, 2.477, 1.78691),
    (102.561, 5.712, 1.81977),
    (-20.143, 28.41, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.105385, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-75")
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
