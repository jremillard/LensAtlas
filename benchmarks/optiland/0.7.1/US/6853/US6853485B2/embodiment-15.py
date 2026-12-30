"""Whole endoscope with three relays, 12 pieces of glass or plastic, 110 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.078  # no value depends on it
DISTANCE = 8.6  # of the object

ASPHERES = {  # surface: K
    11: (5.3,),
    15: (-2.7,),
    17: (11.3,),
    20: (-1.0,),
    21: (-10.7,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.3, 1.7762),  # 1
    (0.6, 0.8, None),
    (INF, 1.8, 1.7762),
    (INF, 0.7, 1.7762),
    (INF, 1.0, 1.7762),  # 5
    (-1.6, 2.9, None),
    (INF, 3.0, 1.7762),
    (INF, 4.0, 1.7762),
    (-4.6, 0.3, None),
    (INF, 31.0, 1.8126),  # 10
    (4.5, 0.01, None),
    (2.7, 28.0, 1.7762),
    (INF, 2.0, None),
    (INF, 2.1, None),
    (7.6, 28.0, 1.7762),  # 15
    (INF, 0.3, None),
    (7.1, 20.5, 1.7762),
    (INF, 2.0, None),
    (INF, 2.0, None),
    (5.62, 31.0, 1.7762),  # 20
    (-6.8, 0.3, None),
    (INF, 31.0, 1.7762),
    (INF, 1.97, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6853485B2/embodiment-15")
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
