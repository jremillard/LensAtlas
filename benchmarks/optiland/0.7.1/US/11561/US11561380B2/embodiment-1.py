"""Fisheye lens for a camera, 0.914 mm, f/2, 215 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.046  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.0360936, -0.0059909, 0.000221927, 3.66687e-05, -4.60173e-06),
    4: (-0.466402, 0.0500065, 0.0604932, -0.0350474, 0.0314135, -0.0109696),
    5: (0.0, -0.0353407, 0.0208968, -0.0144401, -0.000706547, 0.00164926),
    6: (0.0, 0.0209869, 0.00319045, -0.0101598, 0.00585313, -0.000448093),
    10: (0.0, 0.0766279, -0.153653, 0.141002, -0.0770197, 0.0191731),
    11: (0.0476358, 0.624629, -0.908358, 0.56871, -0.166042, 0.00329393),
    12: (-1.2063, 0.0228623, -0.032688, 0.0386973, -0.0189499, 0.00411829),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.08, 1.73, 1.876),  # 1
    (2.63, 1.538, None),
    (-17.806, 0.6, 1.546),
    (1.534, 1.147, None),
    (-17.529, 1.58, 1.641),  # 5
    (-1.948, 0.23, None),
    (INF, 0.06, None),
    (6.89, 1.24, 1.7),
    (-2.42, 0.064, None),
    (-3.775, 0.5, 1.641),  # 10
    (1.329, 1.912, 1.546),
    (-1.962, 0.05, None),
    (INF, 0.88, None),
    (INF, 0.7, 1.5168),
    (INF, 0.07, None),  # 15
    (INF, 0.001, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11561380B2/embodiment-1")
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
out["fL1"] = None  # this program cannot calculate it
out["fL12"] = None  # this program cannot calculate it
print(json.dumps(out))
