"""Wafer-level camera lens, 6 layers. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.7573, 0.1095, 0.05097, 0.25945, -0.21829, 0.0, 0.0),
    3: (-21.005, 0.06048, 1.25031, -4.4746, 9.34938, 0.0, 0.0),
    5: (0.0, -0.64324, 0.9398, -3.83695, -7.29161, 55.00058, -103.79062),
    7: (0.0, -0.16396, 0.10583, -0.1122, 0.05372, -0.01406, 0.00139),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.90564182, 0.28, 1.511),  # 1
    (INF, 0.7, 1.516),
    (INF, 0.025, 1.596),
    (2.918080373, 0.325862511, None),
    (-3.621744275, 0.025, 1.596),  # 5
    (INF, 0.8, 1.516),
    (INF, 0.385, 1.596),
    (4.937975298, 0.25, None),
    (INF, 0.5, 1.52),
    (INF, 0.038957922, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8279535B2/embodiment-3")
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
