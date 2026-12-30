"""Miniature camera lens, 2 elements, 5.51 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 2
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00087436, -1.31015e-07, -2.53846e-10, -4.56667e-13),
    2: (0.0, -0.000748944, -1.1921e-07, -2.68379e-10, -4.81835e-13),
    3: (0.0, -0.000748762, -2.53188e-07, -3.80999e-10, -6.58368e-13),
    4: (0.0, 0.00216692, -1.80991e-07, -3.94817e-10, -6.83533e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-3.976, 4.3, 1.80831),  # 1
    (-7.281, 0.6, None),
    (4.997, 3.8, 1.77621),
    (59.999, 1.0, None),
    (INF, 0.8, 1.51825),  # 5
    (INF, 4.476049, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6011660A/table-2")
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
# From surface 4, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[3:-1])
print(json.dumps(out))
