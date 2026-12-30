"""Night vision objective, 7 elements, f/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K
    12: (1.032,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (81.82, 16.0, 1.81265),  # 1
    (362.88, 0.4, None),
    (56.89, 23.99, 1.74795),
    (-144.99, 2.8, 1.92765),
    (37.48, 14.0, None),  # 5
    (INF, 6.0, None),
    (-49.89, 2.8, 1.70587),
    (-168.03, 11.8, 1.74795),
    (-50.89, 7.2, None),
    (72.15, 16.0, 1.79227),  # 10
    (173.55, 12.0, None),
    (67.62, 23.99, 1.52458),
    (86.67, 16.0, None),
    (INF, 0.0, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4266848A/objective-fig-3")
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
