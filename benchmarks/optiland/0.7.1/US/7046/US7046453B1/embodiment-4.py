"""Zoom lens, 5 elements, 5.239 to 9.071 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.26  # no value depends on it

POSITIONS = {  # d2, d8, d12
    1: (4.851, 2.981, 0.5),
    2: (2.962, 4.87, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-6.651, -0.01776137, 0.002587407, -0.0001600197, 2.851552e-06),
    2: (-7.7294, -0.003499917, 0.0001190527, 0.0003367767, -2.86085e-05),
    7: (-1.0, -0.02159358, -0.009661138, -0.0036002, 0.001654988),
    8: (2.3876, -3.432277e-05, -0.013457811, 0.002400977, 2.62352e-05),
}  # fmt: skip


def rows(d2, d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-7.549, 0.6, 1.491),  # 1
        (3.68, d2, None),
        (2.588, 2.014, 1.713),
        (-5.913, 0.412, None),
        (-2.721, 0.6, 1.805),  # 5
        (23.966, 0.199, None),
        (3.904, 0.72, 1.521),
        (5.156, d8, None),
        (10.529, 1.243, 1.602),
        (-625.866, 0.6, None),  # 10
        (INF, 0.3, 1.517),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7046453B1/embodiment-4")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["bf_2"] = focus(lens)
print(json.dumps(out))
