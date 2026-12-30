"""Wide-angle infrared lens with a cold stop, f = 6 mm, F/0.7, field 120 degrees. Optiland 0.7.1.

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
    3: (9.118296,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (62.41336, 2.5, 4.003073),  # 1
    (32.07998, 60.0, None),
    (-82.42941, 3.0, 4.003073),
    (-74.76767, 34.0, None),
    (-64.26079, 5.0, 4.003073),  # 5
    (-53.56433, 1.0, None),
    (38.22219, 5.0, 4.003073),
    (53.00037, 8.0, None),
    (INF, 17.435026, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5446581A/table-ix")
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
