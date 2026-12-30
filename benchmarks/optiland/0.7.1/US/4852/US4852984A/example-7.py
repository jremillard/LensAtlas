"""Camera lens, 10 elements, 100 mm, f/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -2.82629e-08, -7.951e-12, -3.01197e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (156.22, 8.96, 1.60311),  # 1
    (-554.0, 0.18, None),
    (94.7, 7.8, 1.6968),
    (265.53, 0.18, None),
    (72.35, 17.46, 1.713),  # 5
    (-944.2, 2.44, 1.74077),
    (59.1, 11.31, None),
    (-196.91, 4.88, 1.80518),
    (-77.13, 2.44, 1.618),
    (52.83, 28.64, None),  # 10
    (-39.76, 2.44, 1.7552),
    (163.65, 10.98, 1.7725),
    (-46.37, 0.18, None),
    (244.3, 5.13, 1.883),
    (-351.24, 0.18, None),  # 15
    (76.64, 7.29, 1.713),
    (982.28, 48.256515, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4852984A/example-7")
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
