"""Infrared lens, 4 elements, 2.27 mm, f/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0828, 0.0055384, -0.00051121, 1.8756e-05, -3.3284e-07, 1.8796e-09, -2.2949e-11, 1.2341e-12),
    2: (-0.6341, 0.010293, 0.00074501, -0.00031815, 2.8033e-05, -1.0201e-06, -3.0668e-09, -1.4562e-09),
    3: (-0.3716, -0.0040494, -0.00020569, -4.0892e-05, 3.3903e-07, -1.4268e-07, -3.0926e-09, 3.2054e-09),
    4: (-0.4228, -0.00040971, -3.1534e-05, -2.7005e-06, 4.6058e-07, -1.5426e-08, -3.8711e-10, 1.548e-11),
    10: (166.7381, -0.010552, -0.00010399, -0.00016711, 2.3516e-05, 1.0864e-07, 1.4125e-08, -6.4622e-09),
    11: (-5.7898, -0.0037581, -0.00067061, 8.2684e-05, -3.0586e-06, 4.4467e-07, -1.9207e-08, 2.0274e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.5032, 1.1252, 1.5222),  # 1
    (2.3964, 4.7657, None),
    (-4.3405, 3.435, 1.5222),
    (-4.0844, 0.0687, None),
    (INF, 0.0638, None),  # 5
    (INF, 0.7, 1.5098),
    (INF, 0.0993, None),
    (5.3498, 2.7057, 1.7915),
    (-108.9019, 2.3504, None),
    (-37.169, 1.3898, 1.5695),  # 10
    (-4.3382, 0.075, None),
    (INF, 0.75, 1.5098),
    (INF, 1.4021, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9229201B2/embodiment-2")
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
