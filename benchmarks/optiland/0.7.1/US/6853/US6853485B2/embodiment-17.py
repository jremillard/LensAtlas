"""Whole endoscope with three relays, 13 pieces of glass or plastic, 110 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.075  # no value depends on it
DISTANCE = 8.6  # of the object

ASPHERES = {  # surface: K
    9: (0.58,),
    12: (0.7,),
    16: (-6.6,),
    18: (-9.2,),
    21: (-6.6,),
    22: (5.6,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.3, 1.8126),  # 1
    (0.65, 0.8, None),
    (INF, 1.8, 1.8126),
    (INF, 0.7, 1.8126),
    (INF, 1.5, 1.7901),  # 5
    (-1.68, 2.8, None),
    (INF, 3.0, 1.7901),
    (INF, 5.0, 1.7901),
    (-4.6, 0.3, None),
    (INF, 25.7, 1.8126),  # 10
    (3.47, 1.2, 1.6203),
    (-3.86, 0.3, None),
    (INF, 21.6, 1.7901),
    (INF, 2.0, None),
    (INF, 2.1, None),  # 15
    (7.4, 33.8, 1.7901),
    (INF, 0.4, None),
    (6.92, 27.9, 1.7901),
    (INF, 2.1, None),
    (INF, 2.0, None),  # 20
    (7.4, 29.4, 1.7901),
    (-7.7, 0.4, None),
    (INF, 27.9, 1.7901),
    (INF, 1.98, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6853485B2/embodiment-17")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["m"] = magnification(lens)
print(json.dumps(out))
