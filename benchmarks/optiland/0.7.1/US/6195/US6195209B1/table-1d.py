"""Projection lens with small lateral color for a small panel, 13.4 mm, F/3, table 1D. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 0.67  # no value depends on it
DISTANCE = 990.661  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -4.1055e-08, 7.5201e-09, -7.4178e-11, 6.4778e-14, 1.4525e-16, -3.8985e-20),
    2: (-0.87623, 2.4287e-05, -3.8037e-08, 1.4486e-09, -8.1959e-12, -1.4643e-14, 1.3569e-16),
    13: (0.0, 1.4875e-05, 2.2348e-08, -1.4883e-10, 6.6828e-13, -1.44e-15, 1.9154e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (77.4529, 3.32, 1.5333),  # 1
    (11.2265, 17.524, None),
    (-100.0278, 1.66, 1.713),
    (46.2601, 5.395, 1.69894),
    (-37.3085, 15.90334, None),  # 5
    (INF, 16.77422, None),
    (INF, 7.885, 1.48749),
    (-17.4982, 1.66, 1.80518),
    (-46.0327, 0.415, None),
    (70.7374, 8.3, 1.58913),  # 10
    (-31.5287, 0.415, None),
    (-419.6868, 4.98, 1.49174),
    (-46.9933, 5.57933, None),
    (INF, 30.0, 1.5168),
    (INF, 2.75, 1.45846),  # 15
    (INF, 5.02074, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6195209B1/table-1d")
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
