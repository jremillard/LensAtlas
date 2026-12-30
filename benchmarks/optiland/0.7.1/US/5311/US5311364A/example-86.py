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
    8: (18.302181, -2.64416e-06, 5.47168e-09, 1.23761e-11, 5.67434e-13),
    10: (-0.023854, 1.74573e-06, -1.37818e-08, 1.01485e-11, 4.24066e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.108, 5.946, 1.72916),  # 1
    (122.696, 2.043, 1.78472),
    (42.758, 0.1, None),
    (13.441, 3.115, 1.84666),
    (9.744, 10.408, None),  # 5
    (-9.642, 2.858, 1.74077),
    (-13.545, 0.1, None),
    (-115.595, 1.0, 1.68893),
    (82.515, 5.692, 1.72916),
    (-19.815, 27.971, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.133843, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-86")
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
