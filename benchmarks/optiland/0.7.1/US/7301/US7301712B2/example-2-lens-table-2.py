"""Miniature camera lens, 3 elements, 3.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (17.3876, -0.16527, 0.16223, -0.79356, 0.43502),
    3: (-3.7934, -0.15515, -0.0012895, 0.0054504, -0.019223),
    4: (0.0, 0.067955, -0.059704, 0.038965, -0.0035723),
    5: (-8.5753, 0.02175, 0.048974, -0.041661, 0.018845),
    6: (0.0, -0.20748, 0.1085, -0.047593, 0.0056268),
    7: (-23.8701, -0.040887, -0.0074333, 0.0072471, -0.0023127),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (-163.0826, 1.2486, 1.717),
    (-0.8468, 0.1, None),
    (-7.1595, 0.6, 1.84666),
    (1.0846, 0.4862, None),  # 5
    (2.8595, 0.9365, 1.52542),
    (21.6886, 0.5, None),
    (INF, 0.5, 1.51633),
    (INF, 0.4488, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7301712B2/example-2-lens-table-2")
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
