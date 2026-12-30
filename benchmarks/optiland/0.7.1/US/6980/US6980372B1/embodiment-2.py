"""Compact camera lens of three plastic lenses, f/3.4, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.2936, -0.7636, 11.53, -354.3, 5309.0),
    2: (9.804, 4.541, -134.0, 41400.0, -952300.0),
    5: (0.107, 2.635, 647.7, -32720.0, 562800.0),
    6: (-0.1867, 6.981, 58.46, -819.5, 1463.0),
    7: (-1.931, -0.1458, 0.276, 27.66, -30.98),
    8: (-1.517, -5.334, 15.86, -71.14, 370.5),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.3, 0.2752, 1.525),  # 1
    (0.748, 0.015, None),
    (INF, 0.0125, None),
    (INF, 0.05, None),
    (-0.315, 0.2502, 1.525),  # 5
    (-0.483, 0.0232, None),
    (1.183, 0.2158, 1.525),
    (1.784, 0.0523, None),
    (INF, 0.116, 1.5),
    (INF, 0.2322, None),  # 10
    (INF, -0.001739865, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6980372B1/embodiment-2")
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
out["image"] = focus(lens)
print(json.dumps(out))
