"""Miniature camera lens, 4 elements, 4.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (3.7466, -0.0080644, 0.0041382, -0.00396),
    5: (-1647.4094, 0.01393, 0.00039433, -0.0057048),
    6: (0.0, 0.070783, 0.008441, -0.0042873),
    7: (-1.0334, 0.01169, 0.0033723, 0.00249),
    8: (-2.1492, -0.033462, 0.0038646, -0.00012433),
    9: (-3.3808, -0.027513, 0.0016517, -9.0825e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (2.7407, 0.912, 1.51633),
    (-8.6454, 0.3395, None),
    (-4.3919, 0.6, 1.58423),
    (19.7384, 0.5228, None),  # 5
    (-1.9837, 0.8151, 1.52542),
    (-1.5571, 0.2, None),
    (1.8961, 0.9033, 1.52542),
    (1.6142, 2.2572, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7206143B2/example-1-lens-table-9")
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
