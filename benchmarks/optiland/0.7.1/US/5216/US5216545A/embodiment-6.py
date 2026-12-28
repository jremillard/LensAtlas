"""US5216545A/embodiment-6: microscope objective, 6 elements, 8.158 mm, NA 0.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 7.50536

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00028884, 2.0573e-05, -1.2161e-06, 3.4861e-08),
    3: (0.0, 4.7626e-06, 5.1012e-06, -1.101e-07, 2.3598e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-5.7811, 1.31, 1.65128),  # 1
    (25.4687, 2.7, 1.7725),
    (-7.7746, 15.4091, None),
    (13.5923, 3.2, 1.56873),
    (-12.2735, 1.02, 1.74),  # 5
    (-27.8541, 0.1, None),
    (8.0421, 2.32, 1.816),
    (89.5093, 5.1732, 1.7847),
    (4.9786, 1.895, None),
    (INF, -0.29618, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US5216545A/embodiment-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
print(json.dumps(out))
