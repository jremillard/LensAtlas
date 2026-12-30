"""Camera lens, 6 elements, 29.011 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    5: (0.0, -3.31420091e-05, 0.00063280078, -0.000794791014, 0.000516490736, -0.000185256318, 3.42570943e-05, -2.85113391e-06, 5.71858508e-08),
    6: (0.0, 2.52530968e-05, 0.000393468129, -0.000336277844, 0.000141716341, -2.6795542e-05, -5.25408104e-07, 8.03629915e-07, -7.33388738e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.2575, 0.8, 1.92286),  # 1
    (12.4999, 2.51, 1.882997),
    (132.363, 1.67, None),
    (INF, 3.42, None),
    (-12.6926, 1.3, 1.568645),  # 5
    (42.2729, 1.24, None),
    (39.5446, 4.49, 1.729157),
    (-10.8939, 3.5, None),
    (-8.0453, 0.9, 1.688931),
    (-46.7537, 1.8, None),  # 10
    (53.3616, 4.2, 1.834807),
    (-51.1095, 1.67, None),
    (INF, 2.8, 1.55),
    (INF, 7.801306, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9465195B2/table-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
