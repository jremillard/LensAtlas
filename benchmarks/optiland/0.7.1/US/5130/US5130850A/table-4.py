"""Projection television lens, 8 lenses, F/1.19, f = 123.752 mm. Optiland 0.7.1.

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
DISTANCE = 1406.7  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (1.952598, 8.4008e-08, 5.72336e-11, 1.57689e-14, -6.97782e-18),
    4: (1.597137, 2.70261e-07, 1.02673e-10, 1.57375e-14, -7.20617e-18),
    12: (50.0, -1.27726e-06, -1.77772e-10, -5.52341e-14, 1.75825e-18),
    13: (9.401122, -8.4222e-07, -2.61192e-10, -2.739e-15, -5.69991e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (127.384, 16.723, 1.59162),  # 1
    (1008.508, 1.178, None),
    (143.716, 6.886, 1.49425),
    (168.892, 23.745, None),
    (-660.773, 3.935, 1.62442),  # 5
    (167.559, 23.629, None),
    (99.473, 24.777, 1.59162),
    (-85.814, 3.935, 1.62443),
    (-526.15, 13.681, None),
    (168.08, 16.723, 1.59162),  # 10
    (-640.64, 32.413, None),
    (-1111.572, 8.263, 1.49425),
    (-241.327, 11.0, None),
    (-62.557, 3.675, 1.62443),
    (INF, 14.1, 1.40196),  # 15
    (INF, 14.5, 1.5398),
    (-550.0, 0.0, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5130850A/table-4")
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
