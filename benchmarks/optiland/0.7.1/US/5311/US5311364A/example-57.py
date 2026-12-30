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
    4: (-0.045443, -3.56915e-06, -1.26981e-08, 1.63937e-10, -3.04759e-12),
    6: (0.002306, -8.61933e-06, 5.71006e-08, -2.89816e-09, 3.14123e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.476, 6.657, 1.816),  # 1
    (136.781, 1.981, 1.79302),
    (39.624, 0.1, None),
    (15.943, 2.876, 1.847),
    (10.819, 9.753, None),  # 5
    (-10.645, 2.292, 1.847),
    (-14.515, 0.1, None),
    (-86.3, 1.526, 1.79578),
    (85.752, 4.882, 1.835),
    (-20.658, 28.786, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.096416, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-57")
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
