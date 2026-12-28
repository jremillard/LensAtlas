"""US5216545A/embodiment-3: microscope objective, 6 elements, 8.574 mm, NA 0.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 7.88808

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.00030437, -1.5628e-06, 1.2259e-08, -6.9258e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (14.7538, 2.7, 1.58313),  # 1
    (-11.7704, 1.31, 1.816),
    (46.9324, 20.5708, None),
    (99.7867, 3.2, 1.497),
    (-7.6574, 1.02, 1.7847),  # 5
    (-9.3436, 0.1, None),
    (5.8202, 2.32, 1.816),
    (-62.0406, 4.6183, 1.7847),
    (3.3829, 1.895, None),
    (INF, -0.31693, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US5216545A/embodiment-3")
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
