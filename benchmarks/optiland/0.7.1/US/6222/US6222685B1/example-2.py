"""Camera lens, 5 elements, 6.19 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0002874452, 3.831024e-07, 3.341652e-08, 1.626714e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (15.9048, 2.04477, 1.72),  # 1
    (4.3923, 5.0, None),
    (11.5649, 1.75069, 1.84666),
    (78.3111, 5.93685, None),
    (-38.0331, 0.91204, 1.84666),  # 5
    (6.5164, 2.79182, 1.713),
    (-10.0014, 0.20012, None),
    (14.1156, 1.98059, 1.835),
    (-74.8459, 3.0, None),
    (INF, 4.328, 1.51633),  # 10
    (INF, 4.025674, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6222685B1/example-2")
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
