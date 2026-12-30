"""Laser scanning lens, 2 elements, 300 mm line. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.78  # um
STOP = 1
EPD = 1.0  # no value depends on it
DISTANCE = -265.423  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, -8.155e-09, -6.357e-14, 1.385e-16, 4.191e-20, -1.235e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1491.157, 8.0, 1.51118),  # 1
    (167.204, 64.0, None),
    (290.725, 10.0, 1.78571),
    (1298.904, 157.47, None),
    (INF, 5.0, 1.51118),  # 5
    (INF, 131.446, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5680244A/embodiment-10")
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["h"] = None  # this program cannot calculate it
print(json.dumps(out))
