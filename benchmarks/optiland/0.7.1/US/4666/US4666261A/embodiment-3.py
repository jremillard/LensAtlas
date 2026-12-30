"""Projection lens, 4 elements, 159.97 mm, f/1.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1266.983412  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (1.52483, 7.11914e-08, 2.73328e-12, 8.39494e-17, 8.82959e-22),
    5: (-0.659654, 1.59387e-08, 6.75411e-13, -2.84273e-17, -7.31435e-22),
    7: (-0.375923, -5.18146e-07, 3.92901e-10, -1.26009e-13, 1.32591e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 7.0, 1.492),  # 1
    (800.0, 155.0, None),
    (4411.585, 28.0, 1.51633),
    (-206.29, 1.0, None),
    (147.522, 27.0, 1.492),  # 5
    (-2536.109, 165.0, None),
    (-91.828, 4.0, 1.492),
    (INF, 9.97, None),
    (INF, 10.0, 1.51633),
    (INF, -0.000156, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4666261A/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = abs(magnification(lens))
print(json.dumps(out))
