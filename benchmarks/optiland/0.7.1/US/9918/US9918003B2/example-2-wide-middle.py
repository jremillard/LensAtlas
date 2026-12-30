"""Miniature camera lens, 6 elements, 7.5 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.37  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (-4.55173, 0.00104524, 5.22673e-05),
    2: (1.07655, -0.00268944, 0.00017636),
    3: (-5.98889, -0.00772514, 0.000493606),
    4: (-6.75596, -0.00498007, 0.000507961),
    6: (-78.9069, -0.0026985, 0.000352609),
    7: (-22.7576, 0.00142455, -1.01831e-05),
    8: (-33.3768, 0.00450455, -0.000218686),
    9: (-0.0268795, -0.000295824, 0.000105748),
    10: (-2.20833, 0.00337019, 3.11853e-05),
    11: (1.71227, -4.49146e-05, 0.000117908),
    12: (0.570869, -0.00354385, 0.000246582),
    13: (-1.78719, -0.000783362, 0.000359345),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.207, 1.3, 1.72916),  # 1
    (4.0, 1.95, None),
    (7.876, 1.4, 1.5924),
    (4.755, 0.97, None),
    (INF, 0.2, None),  # 5
    (11.962, 0.8, 1.80518),
    (5.782, 0.2, None),
    (7.462, 1.2, 1.64),
    (-5.083, 1.35, None),
    (4.011, 1.8, 1.5924),  # 10
    (7.357, 1.28, None),
    (12.505, 1.0, 1.84666),
    (5.927, 4.543977, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9918003B2/example-2-wide-middle")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
