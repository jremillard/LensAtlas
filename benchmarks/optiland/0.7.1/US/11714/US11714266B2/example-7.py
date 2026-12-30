"""Dot projector lens, 3 lenses, 5 mm, NA 0.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.1123, 0.36665, 0.071876, -11.553, 90.243, -308.89, 516.04, -334.32),
    2: (-0.0864, 0.2173, 4.7081, -77.795, 729.8, -3629.0, 9269.5, -9385.6),
    3: (1.5309, -8.7775e-14, 9.7406e-12, -3.9537e-10, 7.788e-09, -8.0104e-08, 4.1377e-07, -8.4744e-07),
    4: (0.6639, 0.45656, 1.0651, -17.196, 280.99, -2153.9, 7775.6, -10323.0),
    5: (-1.8808, -0.037216, -0.21248, 1.4819, -5.7165, 11.906, -12.614, 5.3694),
    6: (-0.388, -0.033606, -0.023352, -0.13803, 0.523, -1.2156, 1.2708, -0.55931),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.99, 0.5676, 1.62),  # 1
    (4.6633, 0.7783, None),
    (-0.817, 0.28, 1.63),
    (1.1835, 0.7092, None),
    (-3.8348, 0.6949, 1.63),  # 5
    (-0.9529, -0.5253, None),
    (INF, 700.0, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11714266B2/example-7")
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
