"""US5216545A/embodiment-8: microscope objective, 4 elements, 1.907 mm, NA 1.234. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.70648

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00015859, 4.4997e-06, 2.7856e-06, -5.2578e-06),
    4: (0.0, -0.0095618, -0.0014577, 0.00019322, -2.6279e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.726, 2.15, 1.497),  # 1
    (-3.7352, 1.41, 1.74),
    (6.3479, 0.5778, None),
    (2.7576, 1.53, 1.6425),
    (-5.0042, 0.08, None),  # 5
    (1.0496, 1.2759, 1.51633),
    (INF, 0.2326, None),
    (INF, 0.01358, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US5216545A/embodiment-8")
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
