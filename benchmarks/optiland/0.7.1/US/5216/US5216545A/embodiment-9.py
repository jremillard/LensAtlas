"""US5216545A/embodiment-9: microscope objective, 3 elements, 4.684 mm, NA 0.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 6.0892

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 0.0031647, -3.8485e-05, 3.0599e-05, -1.6115e-06),
    4: (0.0, -0.0035111, 0.00060909, -0.00064876, 8.3669e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.0036, 3.8645, 1.60323),  # 1
    (-3.7621, 0.9, 1.84666),
    (-46.7343, 3.6132, None),
    (2.4784, 2.8388, 1.755),
    (34.8132, 0.7009, None),  # 5
    (INF, -0.00587, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US5216545A/embodiment-9")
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
