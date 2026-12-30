"""Lens for a micromirror projector: condenser that images the end of a light rod on the panel, magnification 3.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 7.7  # of the object

ASPHERES = {  # surface: K
    2: (-0.5,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-548.92, 5.5, 1.62041),  # 1
    (-11.206, 8.8, None),
    (188.672, 1.5, 1.7552),
    (14.311, 10.0, 1.62041),
    (-18.584, 0.0, None),  # 5
    (INF, 75.6, None),
    (40.1, 5.5, 1.62041),
    (INF, 0.0, None),
    (INF, 18.731, 1.5168),
    (INF, 19.572, 1.5168),  # 10
    (INF, 3.192, None),
    (INF, 2.823, 1.5168),
    (INF, 0.6335892, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6382799B1/illumination-lens-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            extra = {"conic": ASPHERES[i][0]}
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
