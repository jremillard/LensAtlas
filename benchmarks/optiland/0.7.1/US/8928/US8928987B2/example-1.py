"""US8928987B2/example-1: microscope objective, 5 elements, 4.5 mm, NA 0.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.53

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.1539, 0.02578, 0.002236, -0.0037672, 0.0),
    2: (-5.0, 0.013838, 0.00057848, -0.00041265, 0.0),
    3: (3.5929, -0.034244, 0.032268, 0.0021329, 0.0),
    4: (1.5046, -0.053763, 0.029705, 0.00069808, 0.0),
    5: (1.3514, -0.017655, 0.0033527, 0.0, 0.0),
    6: (-1.5753, 0.041155, -0.014678, 0.0, 0.0),
    7: (-0.86895, 0.10585, -0.017929, -0.0016927, 0.0),
    8: (-1.259, 0.017655, 0.002579, 0.0, 0.0),
    9: (-0.81764, 0.077369, -0.010338, -0.00010829, 9.8389e-05),
    10: (15.0, -0.015292, 0.0026082, -0.00069681, 3.0641e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.74, 0.7, 1.5307),  # 1
    (-8.27, 0.04, None),
    (7.77, 0.33, 1.6349),
    (2.01, 0.63, None),
    (-2.82, 0.55, 1.5307),  # 5
    (-1.27, 0.31, None),
    (-1.16, 0.69, 1.5307),
    (-1.08, 0.55, None),
    (-1.58, 0.41, 1.5307),
    (39.28, 0.93, None),  # 10
    (INF, 0.17, 1.5163),
    (INF, 0.0223, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US8928987B2/example-1")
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
