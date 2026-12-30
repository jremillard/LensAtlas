"""Three element objective with plastic aspheres, 12 mm F/1.4, example II. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.6  # no value depends on it

ASPHERES = {  # surface: K
    1: (-0.81198436,),
    2: (-20.27948769,),
    3: (-1.0,),
    4: (-1.0,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.381212, 3.7, 1.49168),  # 1
    (-14.13758, 0.825, None),
    (-12.11823, 0.8, 1.59028),
    (4.291187, 1.123, None),
    (9.4018, 2.697, 1.734),  # 5
    (-9.4018, 7.994872, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3944337A/example-ii")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
