"""Projection lens with a very long back focus, 77.94 mm, F/4. Optiland 0.7.1.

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
DISTANCE = 3043.69  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-12.8992, 1.04258e-06, -4.2778e-10, 1.23588e-13, -1.75548e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (549.654, 3.0, 1.51825),  # 1
    (70.182, 10.0, None),
    (INF, 3.0, 1.59143),
    (112.813, 20.87, None),
    (-212.365, 2.5, 1.59143),  # 5
    (90.75, 12.0, 1.79191),
    (-454.393, 129.06, None),
    (-183.541, 2.0, 1.79191),
    (431.921, 8.5, 1.51825),
    (-130.503, 0.34, None),  # 10
    (1263.663, 6.7, 1.51825),
    (-188.283, 0.2, None),
    (159.64, 7.4, 1.51825),
    (-5902.96, 237.0, None),
    (108.262, 12.0, 1.49383),  # 15
    (INF, 0.2, 1.4),
    (INF, 2.0, 1.51825),
    (INF, 109.0, 1.4415),
    (INF, 2.0, 1.51825),
    (INF, 12.0, None),  # 20
    (INF, 2.2, 1.51825),
    (INF, 0.0, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5795047A/table-2")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
