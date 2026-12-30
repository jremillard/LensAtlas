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
    5: (0.021229, 4.42128e-06, 5.25264e-08, -1.11641e-09, 3.2945e-11),
    10: (-0.052434, 2.26624e-06, -9.42767e-09, 6.61839e-11, -1.47251e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.956, 6.368, 1.816),  # 1
    (114.185, 2.016, 1.84666),
    (41.764, 0.1, None),
    (16.202, 3.304, 1.84666),
    (11.05, 10.827, None),  # 5
    (-9.962, 2.724, 1.84666),
    (-13.6, 0.1, None),
    (-136.593, 1.586, 1.84666),
    (118.474, 4.798, 1.816),
    (-21.27, 28.037, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.120814, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-79")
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
