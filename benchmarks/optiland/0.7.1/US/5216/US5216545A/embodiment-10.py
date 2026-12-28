"""US5216545A/embodiment-10: microscope objective, 3 elements, 4.597 mm, NA 0.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 5.9761

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 5.6297e-05, -0.00015957, 2.1248e-05, -9.3051e-07),
    4: (0.0, -0.0015604, 0.00094403, -0.00031243, 2.8655e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.7008, 3.0, 1.456),  # 1
    (-6.6292, 0.9, 1.84666),
    (-14.6434, 2.2139, None),
    (3.5548, 4.0289, 1.755),
    (-59.7239, 0.7022, None),  # 5
    (INF, -0.00316, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US5216545A/embodiment-10")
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
