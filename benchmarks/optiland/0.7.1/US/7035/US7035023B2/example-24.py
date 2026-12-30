"""Miniature camera lens, 3 elements, 4.3 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-19.7956, -0.030482, -0.228705, 0.659758, -0.889772),
    3: (-6.89457, -0.253633, 0.204009, -0.129954, -0.00130197),
    4: (-1.88295, 0.0276209, 0.0652651, -0.0155538, -0.0821704),
    5: (-4.56242, 0.0665126, 0.00716885, -0.000793434, -0.0031441),
    6: (-4.95466, 0.000966847, -0.000906469, 0.000363791, -4.72104e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.05, None),  # 1
    (6.761, 1.3, 1.80572),
    (-1.475, 0.35, None),
    (-0.764, 0.9, 1.8331),
    (-2.312, 0.66, None),  # 5
    (3.398, 1.3, 1.5094),
    (67.661, 0.93, None),
    (INF, 0.75, 1.51633),
    (INF, 0.62066, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7035023B2/example-24")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
