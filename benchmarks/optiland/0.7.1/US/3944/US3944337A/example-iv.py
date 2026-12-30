"""Three element objective with plastic aspheres, 12.01 mm F/1.4, example IV. Optiland 0.7.1.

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
    1: (-0.75823196,),
    2: (-25.72410942,),
    4: (-1.0,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.398381, 3.517, 1.49168),  # 1
    (-15.54729, 0.825, None),
    (-13.094, 0.9, 1.59028),
    (4.349238, 1.135, None),
    (9.5029, 2.716, 1.734),  # 5
    (-9.5029, 8.095647, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3944337A/example-iv")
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
