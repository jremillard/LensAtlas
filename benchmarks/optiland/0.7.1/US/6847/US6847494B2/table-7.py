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
    2: (-1.356842, 0.0, 0.0, 0.0, 0.0),
    5: (-1.567493, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -0.002473807, -1.801932e-05, 6.771738e-07, -1.057451e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 17.0, None),  # 1
    (6.2147, 3.339, 1.492),
    (-224.8469, 0.21, None),
    (26.8436, 1.423, 1.583),
    (3.6556, 0.939, None),  # 5
    (4.8175, 3.574, 1.492),
    (-16.4096, 2.444, None),
    (INF, 0.33, 1.55),
    (INF, 4.635, None),
    (INF, 0.725, 1.57),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6847494B2/table-7")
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
