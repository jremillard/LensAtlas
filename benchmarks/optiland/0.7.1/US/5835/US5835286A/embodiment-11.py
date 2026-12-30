"""Camera lens, 10 elements, 55 mm, f/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -9.0893e-07, -7.2352e-10, 1.5898e-13, -2.264e-16),
    15: (0.0, -1.7092e-06, -2.6621e-10, 2.4384e-12, 2.3184e-16),
    17: (0.0, 7.8445e-06, -1.8394e-09, 1.694e-11, 9.7284e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (57.3044, 7.6187, 1.6968),  # 1
    (167.343, 0.1, None),
    (54.768, 7.4012, 1.80518),
    (282.173, 0.3, None),
    (177.7464, 2.6, 1.6668),  # 5
    (29.5115, 3.79, None),
    (43.5557, 8.5932, 1.7725),
    (-680.9226, 2.6, 1.71736),
    (31.4802, 7.5627, None),
    (INF, 4.9384, None),  # 10
    (-55.2618, 2.2028, 1.6668),
    (37.2189, 12.1948, 1.7725),
    (-58.266, 0.1, None),
    (50.1138, 15.9262, 1.7725),
    (-100.1202, 2.3273, None),  # 15
    (-430.8372, 20.5787, 1.7725),
    (-120.5135, 4.0206, None),
    (-40.5468, 2.6, 1.6668),
    (383.8452, 7.006684, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5835286A/embodiment-11")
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
