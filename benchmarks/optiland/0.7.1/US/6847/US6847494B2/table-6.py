"""Magnifier for a small display, 3 aspheric elements, 13 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.65  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.07848, -9.597174e-06, 6.443622e-08, 8.515111e-08, -8.389589e-10),
    5: (-0.9062283, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 0.0006436675, 7.271238e-06, -3.21657e-07, 2.184924e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 17.0, None),  # 1
    (6.1438, 3.188, 1.492),
    (95.4845, 0.335, None),
    (26.9536, 1.28, 1.583),
    (4.6575, 0.744, None),  # 5
    (7.1693, 3.314, 1.492),
    (-12.0107, 2.657, None),
    (INF, 0.33, 1.55),
    (INF, 4.635, None),
    (INF, 0.725, 1.57),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6847494B2/table-6")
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
