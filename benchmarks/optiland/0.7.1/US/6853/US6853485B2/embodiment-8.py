"""Whole endoscope with one relay, 5 pieces of glass or plastic, 60 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.28  # no value depends on it
DISTANCE = 6.0  # of the object

ASPHERES = {  # surface: K
    3: (-0.64,),
    5: (57.0,),
    7: (-1.0,),
    8: (-0.3,),
    10: (-0.7,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 3.2, None),  # 1
    (INF, 2.5, 1.4938),
    (-2.5, 3.0, None),
    (INF, 2.0, 1.4938),
    (-26.0, 24.7, None),  # 5
    (INF, 2.0, 1.4938),
    (-9.2, 25.0, None),
    (-4.3, 1.2, 1.5901),
    (INF, 2.0, 1.4938),
    (-3.61, 28.35, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6853485B2/embodiment-8")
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
