"""Camera lens, 9 elements, 100 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    15: (0.0, 1.0748e-06, 2.4735e-07, 0.0, 3.292e-11, 0.0, -3.7519e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (565.058, 5.634, 1.61762),  # 1
    (85.879, 29.577, None),
    (-392.509, 5.634, 1.6335),
    (153.619, 9.589, None),
    (141.891, 17.746, 1.7425),  # 5
    (-232.814, 22.535, None),
    (123.233, 15.775, 1.7545),
    (1038.184, 0.563, None),
    (128.283, 30.986, 1.762),
    (86.648, 33.803, None),  # 10
    (-56.441, 5.634, 1.7552),
    (137.167, 18.31, 1.72),
    (-92.695, 0.563, None),
    (-408.951, 9.859, 1.713),
    (-200.031, 0.563, None),  # 15
    (1017.179, 17.746, 1.713),
    (-101.397, 105.776515, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4806003A/embodiment-3")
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
