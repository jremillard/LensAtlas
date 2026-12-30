"""Whole endoscope with three relays, 19 pieces of glass or plastic, 110 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.081  # no value depends on it
DISTANCE = 8.6  # of the object

ASPHERES = {  # surface: K
    10: (-0.3,),
    14: (-3.45,),
    17: (-4.3,),
    21: (1.08,),
    25: (-7.2,),
    28: (-1.8,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.4, 1.536),  # 1
    (0.53, 0.4, None),
    (INF, 2.0, 1.8126),
    (INF, 1.0, 1.8126),
    (INF, 1.3, 1.536),  # 5
    (-1.2, 2.4, None),
    (INF, 4.2, 1.8126),
    (INF, 2.8, 1.8126),
    (INF, 0.3, None),
    (3.7, 1.5, 1.536),  # 10
    (INF, 29.2, 1.7762),
    (INF, 1.5, 1.595),
    (3.12, 1.5, 1.536),
    (-4.31, 0.5, None),
    (INF, 29.2, 1.7762),  # 15
    (INF, 1.5, 1.536),
    (-5.12, 2.3, None),
    (INF, 2.2, None),
    (INF, 25.0, 1.8126),
    (INF, 0.3, None),  # 20
    (4.47, 1.5, 1.536),
    (INF, 19.6, 1.7762),
    (INF, 2.3, None),
    (INF, 2.2, None),
    (3.42, 1.5, 1.536),  # 25
    (INF, 25.0, 1.8126),
    (INF, 1.5, 1.536),
    (-5.12, 0.3, None),
    (INF, 25.0, 1.8126),
    (INF, 5.52, None),  # 30
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6853485B2/embodiment-16")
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
