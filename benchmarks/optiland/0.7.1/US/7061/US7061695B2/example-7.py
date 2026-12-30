"""Camera lens, 3 elements, 5 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (19.20642, -0.010243737, -0.009270858, -0.012141643, -0.0047005287, 0.0, 0.0),
    4: (0.0, 0.044252743, 0.068139433, 0.024501737, -0.059331288, 0.00035363612, 0.035807664),
    5: (0.0, 0.05961281, 0.016783025, 0.01574746, -0.0030817803, -0.003108184, 0.0015326313),
    7: (0.0, -0.018042455, 0.0014764062, -0.0001763396, 7.0521326e-06, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.6628, 1.159, 1.53),  # 1
    (5.72, 0.2, None),
    (INF, 0.757, None),
    (-1.07837, 0.698, 1.59),
    (-1.54155, 0.085, None),  # 5
    (8.13254, 1.672, 1.53),
    (13.63016, 1.27, None),
    (INF, 0.4, 1.517),
    (INF, 0.025, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7061695B2/example-7")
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
