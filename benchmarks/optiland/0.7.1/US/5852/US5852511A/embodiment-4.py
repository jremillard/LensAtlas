"""Plastic relay for endoscopes, magnification 1, NA 0.1144. Optiland 0.7.1.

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
DISTANCE = 18.3529  # of the object

ASPHERES = {  # surface: K
    1: (-2.3189,),
    2: (-2.3189,),
    4: (-2.3189,),
    5: (-2.3189,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (22.9481, 18.2943, 1.52566),  # 1
    (-22.9481, 18.3529, None),
    (INF, 18.3529, None),
    (22.9481, 18.2943, 1.52566),
    (-22.9481, 18.3529, None),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5852511A/embodiment-4")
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
out["image_distance"] = None  # this program cannot calculate it
print(json.dumps(out))
