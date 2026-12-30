"""Lens for a micromirror projector: wide projection lens, magnification 1/75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.64  # no value depends on it
DISTANCE = 940.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-1.0, -1.4732e-05, -2.5711e-08, -3.1031e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (128.643, 3.4, 1.497),  # 1
    (19.866, 6.9, None),
    (31.541, 4.3, 1.493),
    (18.345, 34.0, None),
    (22.373, 2.4, 1.618),  # 5
    (12.227, 2.1, None),
    (16.628, 2.4, 1.67339),
    (-399.082, 0.0, None),
    (INF, 9.45, None),
    (-50.979, 2.5, 1.7552),  # 10
    (20.485, 6.2, 1.618),
    (-22.02, 1.6, None),
    (-9048.956, 1.8, 1.6815),
    (24.696, 3.8, None),
    (-196.973, 4.3, 1.497),  # 15
    (-27.221, 0.3, None),
    (34.349, 7.2, 1.497),
    (-37.552, 7.0, None),
    (INF, 24.0, 1.5168),
    (INF, 3.0, None),  # 20
    (INF, 2.75, 1.50847),
    (INF, 1.224765, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6382799B1/projection-lens-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
