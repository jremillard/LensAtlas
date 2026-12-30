"""Wide-angle infrared lens with a cold stop, f = 6 mm, F/1, field 120 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K
    3: (6.313089,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (65.99509, 2.5, 3.425406),  # 1
    (34.37579, 60.0, None),
    (-59.88651, 3.0, 3.425406),
    (-58.88825, 30.0, None),
    (-76.93851, 3.5, 3.425406),  # 5
    (-52.16937, 7.0, None),
    (25.90995, 3.5, 3.425406),
    (37.17134, 5.0, None),
    (INF, 14.46574, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5446581A/table-i")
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
