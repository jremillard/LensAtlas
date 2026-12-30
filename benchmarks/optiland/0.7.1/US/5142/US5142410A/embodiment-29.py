"""Relay lens of an endoscope, 1:1, NA 0.1009, two rods and a lens between them. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 6.5574  # of the object

ASPHERES = {  # surface: K, A4, A6
    2: (0.0, 0.0013594, -6.7302e-06),
    3: (0.0, 0.0055702, -0.00022417),
    4: (0.0, -0.0055702, 0.00022417),
    5: (0.0, -0.0013594, 6.7302e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (26.1909, 36.0, 1.64),  # 1
    (-6.207, 4.9836, None),
    (-5.0, 4.918, 1.53172),
    (5.0, 4.9836, None),
    (6.207, 36.0, 1.64),  # 5
    (-26.1909, 6.5574, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5142410A/embodiment-29")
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
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
