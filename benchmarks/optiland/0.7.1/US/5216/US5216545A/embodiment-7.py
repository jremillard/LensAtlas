"""US5216545A/embodiment-7: microscope objective, 4 elements, 1.922 mm, NA 1.234. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.7435

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 0.0040712, 0.00076758, -0.00016146, 1.7238e-05),
    4: (0.0, -0.0053103, -0.00144, 0.00026935, -4.411e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.322, 2.15, 1.497),  # 1
    (-3.0602, 1.41, 1.74),
    (347.1101, 2.3251, None),
    (2.705, 1.53, 1.6425),
    (-10.2978, 0.08, None),  # 5
    (0.8702, 1.0578, 1.51633),
    (INF, 0.1755, None),
    (INF, 0.03283, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US5216545A/embodiment-7")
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
