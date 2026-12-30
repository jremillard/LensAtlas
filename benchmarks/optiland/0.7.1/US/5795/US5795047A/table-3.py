"""Projection lens with a very long back focus, 78.344 mm, F/4. Optiland 0.7.1.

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
DISTANCE = 3049.85  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (-7.24454, 4.56346e-07, -8.9055e-11, 7.88822e-15, -1.62184e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (238.4, 3.0, 1.51825),  # 1
    (77.215, 10.0, None),
    (947.809, 3.0, 1.59143),
    (106.298, 29.02, None),
    (180.157, 11.0, 1.79191),  # 5
    (-160.423, 2.87, None),
    (-201.45, 2.5, 1.59143),
    (95.543, 150.78, None),
    (-155.784, 2.0, 1.79191),
    (1482.417, 8.5, 1.51825),  # 10
    (-129.924, 0.4, None),
    (-454.418, 6.7, 1.51825),
    (-152.184, 0.2, None),
    (231.664, 8.6, 1.51825),
    (-253.481, 237.0, None),  # 15
    (114.813, 12.0, 1.49383),
    (INF, 0.2, 1.4),
    (INF, 2.0, 1.51825),
    (INF, 109.0, 1.4415),
    (INF, 2.0, 1.51825),  # 20
    (INF, 12.0, None),
    (INF, 2.2, 1.51825),
    (INF, 0.0, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5795047A/table-3")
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
