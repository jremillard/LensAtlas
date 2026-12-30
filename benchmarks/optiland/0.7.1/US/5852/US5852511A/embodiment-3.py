"""Plastic relay for endoscopes, magnification 1, NA 0.076. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 9.116  # of the object
OBJECT_INDEX = 1.52566

ASPHERES = {  # surface: K
    1: (-2.3156,),
    2: (-2.3156,),
    4: (-2.3156,),
    5: (-2.3156,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-22.966, 36.768, None),  # 1
    (22.966, 9.116, 1.52566),
    (INF, 9.116, 1.52566),
    (-22.966, 36.768, None),
    (22.966, 9.116, 1.52566),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5852511A/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
lens = build(ROWS, distance=DISTANCE, front=OBJECT_INDEX)
out["magnification"] = magnification(lens)
out["image_distance"] = None  # this program cannot calculate it
print(json.dumps(out))
