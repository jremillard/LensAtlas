"""Wide-angle infrared lens with a cold stop, f = 6 mm, F/1, field 170 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K
    3: (7.924001,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (122.24468, 2.5, 3.425406),  # 1
    (36.29113, 56.0, None),
    (-76.15656, 3.0, 3.425406),
    (-65.17392, 33.0, None),
    (-71.96637, 3.5, 3.425406),  # 5
    (-53.16908, 9.0, None),
    (33.25649, 3.5, 3.425406),
    (51.89328, 5.0, None),
    (INF, 2.0, 1.675244),
    (INF, 17.109679, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5446581A/table-vii")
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
