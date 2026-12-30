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
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-25.5256, -0.15903, 0.28109, -0.94603, 0.96575),
    3: (-3.1402, -0.12192, 0.0058307, 0.012448, -0.007192),
    4: (0.0, -0.016052, -0.027695, 0.024775, -0.0039737),
    5: (-5.289, -0.0061415, 0.019045, -0.018452, 0.0048187),
    6: (0.0, -0.062427, 0.078799, -0.025631, 6.4222e-05),
    7: (-1.5765, -0.013739, -0.0083395, 0.01141, -0.0027793),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (-4.6301, 1.4219, 1.52542),
    (-0.7717, 0.1, None),
    (14.7558, 0.6, 1.58423),
    (0.8247, 0.5796, None),  # 5
    (-70.4957, 1.2848, 1.52542),
    (-1.7517, 0.5, None),
    (INF, 1.0, 1.51633),
    (INF, 0.855, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7301712B2/example-4-lens-table-8")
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
