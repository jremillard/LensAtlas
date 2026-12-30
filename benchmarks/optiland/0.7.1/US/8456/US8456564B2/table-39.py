"""Camera lens, 6 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.2704, -0.05248, 0.01886, -0.3301, -0.02198, 0.0),
    4: (11.79, 0.1022, -0.789, 3.276, -9.879, 0.0),
    5: (11.89, 0.07063, -1.156, 1.529, -2.281, 2.829),
    8: (7.572, -0.1438, 0.01077, 0.2102, 0.00881, -0.09653),
    9: (0.2284, -0.6024, 0.407, -0.02178, -0.06746, 0.01816),
    12: (-4.684, -0.231, 0.08978, -0.03411, 0.00957, -0.0007596),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.819, 0.248, 1.52),  # 1
    (INF, 0.35, 1.474),
    (INF, 0.05, 1.52),
    (2.048, 0.311, None),
    (-1.845, 0.05, 1.52),  # 5
    (INF, 0.35, 1.474),
    (INF, 0.25, 1.52),
    (-3.168, 0.144, None),
    (2.202, 0.111, 1.52),
    (INF, 0.35, 1.474),  # 10
    (INF, 0.145, 1.55),
    (1.43, 0.311, None),
    (INF, 0.35, 1.516),
    (INF, 0.066, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8456564B2/table-39")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
