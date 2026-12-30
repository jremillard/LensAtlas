"""Miniature camera lens, 3 elements, 3.676 mm, f/2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.764631, -0.00726845, -0.0569191, 0.0754296, -0.0447161, -0.00503649),
    2: (1.98965, 0.0179067, -0.00268448, -0.0625013, 0.0287093, 0.0),
    3: (-4.49258, -0.0642404, 0.0650987, -0.0681812, -0.014691, 0.0226546),
    4: (-0.334513, 0.0351242, 0.0114274, -0.00219831, -0.00188745, 0.000806597),
    5: (-3.31732, 0.014348, -0.00515036, -4.56345e-05, -0.000396209, 4.88822e-05),
    6: (-0.781942, -0.0553581, 0.0138043, -0.00521437, 0.000471073, 5.67539e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.424, 1.45, 1.497),  # 1
    (-2.712, 0.38, None),
    (-1.0, 0.84, 1.583),
    (-2.768, 0.12, None),
    (1.128, 0.82, 1.497),  # 5
    (1.693, 1.0, None),
    (INF, 0.7, 1.5488),
    (INF, 0.215045, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7196855B2/example-3")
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
