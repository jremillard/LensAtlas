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
    2: (-1.212676, 0.0, 0.0, 0.0, 0.0),
    5: (-0.7743398, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 0.0004399801, 4.799854e-06, -3.529413e-07, 8.495183e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 17.0, None),  # 1
    (6.3194, 3.38, 1.492),
    (-104.3823, 0.181, None),
    (32.1466, 1.449, 1.583),
    (4.3782, 1.053, None),  # 5
    (6.9618, 3.698, 1.492),
    (-11.5122, 2.444, None),
    (INF, 0.33, 1.55),
    (INF, 4.635, None),
    (INF, 0.725, 1.57),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6847494B2/table-5")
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
