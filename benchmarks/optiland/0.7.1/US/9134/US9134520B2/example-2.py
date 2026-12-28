"""US9134520B2/example-2: microscope objective, 10 elements, 3.967 mm, NA 0.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 6.3472

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    8: (0.0, 2.92088e-08, -1.20938e-13, 1.83902e-16, 3.40027e-19, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-8.383, 2.9, 1.75692),  # 1
    (13.0, 3.7, 1.84666),
    (-17.77, 28.2, None),
    (49.958, 4.0, 1.49782),
    (-12.389, 1.2, 1.66755),  # 5
    (10.999, 3.0, 1.49782),
    (INF, 0.2, 1.5276),
    (INF, 0.0, 10001.0),
    (INF, 0.2, 1.5569),
    (INF, 1.3, 1.5168),  # 10
    (-36.594, 0.2, None),
    (12.303, 5.9, 1.49782),
    (-15.062, 1.3, 1.79504),
    (-49.789, 0.2, None),
    (11.202, 5.5, 1.49782),  # 15
    (79.653, 0.1, None),
    (4.398, 4.3, 1.90265),
    (2.722, 1.71, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US9134520B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
            **extra,
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
out["fg1"] = value(build(ROWS[11:18], first=12).paraxial.f2())
out["fg2"] = value(build(ROWS[3:11], first=4).paraxial.f2())
out["fg3"] = value(build(ROWS[0:3]).paraxial.f2())
print(json.dumps(out))
