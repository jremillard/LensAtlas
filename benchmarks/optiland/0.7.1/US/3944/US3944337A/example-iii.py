"""Three element objective with plastic aspheres, 14 mm F/1.4, example III. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.7  # no value depends on it

ASPHERES = {  # surface: K
    1: (-0.80160409,),
    2: (-18.0153334,),
    3: (-1.0,),
    4: (-1.0,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.610052, 4.553, 1.49168),  # 1
    (-15.81218, 1.204, None),
    (-12.22114, 0.9, 1.59028),
    (4.758747, 1.19, None),
    (10.134, 2.96, 1.734),  # 5
    (-10.134, 9.156268, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3944337A/example-iii")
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
