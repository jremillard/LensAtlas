"""Zoom lens, 6 elements, 36.183 to 67.484 mm, f/4.662 to 7.041. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d10, d12
    1: (3.28192, 10.71795, 11.422205),
    2: (11.96239, 2.0, 35.715503),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 9.2198e-05, 1.7733e-07, 4.0587e-12, 1.1523e-10),
    11: (0.0, 7.5635e-05, 4.6872e-07, -6.3734e-09, 3.1727e-11),
}  # fmt: skip


def rows(d3, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (14.7652, 2.6, 1.72916),  # 1
        (39.0982, 1.6368, 1.84666),
        (21.421, d3, None),
        (INF, 2.8842, None),
        (-7.5212, 1.3226, 1.58423),  # 5
        (-9.8985, 0.1, None),
        (-77.1727, 2.0, 1.60311),
        (-16.2564, 0.4, None),
        (-18.3334, 2.5, 1.52542),
        (-11.8898, d10, None),  # 10
        (-14.7576, 1.9, 1.52542),
        (266.6584, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6064531A/example-4")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
