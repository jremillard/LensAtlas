"""Zoom lens, 3 elements, 1.95 to 3.86 mm, f/2.9 to 4.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.099  # no value depends on it

POSITIONS = {  # d2, d4, d6, d10
    1: (2.86, 0.54, 1.187, 0.645866),
    2: (1.832, 0.639, 1.854, 0.645866),
    3: (1.33, 0.784, 2.269, 0.645866),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.014383, -0.00560565, 0.00334813, -0.000681595),
    3: (0.0, -0.053426, -0.0223452, -0.0343808, -0.0161967),
    4: (0.0, 0.00218562, -0.0407056, 0.016592, -0.0257194),
    5: (0.0, -0.0682872, 0.0783944, -0.231453, 0.22658),
    6: (0.0, 0.0595043, 0.01410757, 0.243152, -0.20321),
}  # fmt: skip


def rows(d2, d4, d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (44.986, 0.45, 1.5247),  # 1
        (1.275, d2, None),
        (1.51, 1.0, 1.5247),
        (-2.064, d4, None),
        (-9.488, 0.45, 1.607),  # 5
        (3.287, d6, None),
        (INF, 0.3, 1.517),
        (INF, 0.2, None),
        (INF, 0.4, 1.517),
        (INF, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7072121B2/embodiment-2")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["bf_3"] = focus(lens)
print(json.dumps(out))
