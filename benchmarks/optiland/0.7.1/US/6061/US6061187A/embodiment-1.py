"""Zoom lens, 11 elements, 39.5 to 172.968 mm, f/4.6 to 12.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d21
    1: (2.85, 15.2224, 8.221),
    2: (14.6832, 2.61, 90.979),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-6.22786492, -8.906054653676e-05, 3.827149165004e-07, -1.618405591476e-09),
    17: (-28.72078151, -7.320275643305e-05, 4.13601870749e-07, -2.053958451616e-09),
}  # fmt: skip


def rows(d6, d16, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (-29.623, 1.0, 1.834),  # 1
        (-2795.089, 0.1, None),
        (89.124, 4.0, 1.51823),
        (-27.409, 0.1, None),
        (28.959, 3.11, 1.48749),  # 5
        (-1460.752, d6, None),
        (-22.762, 2.5, 1.835),
        (13.704, 3.5, 1.72825),
        (-36.18, 1.21, None),
        (INF, 1.14, None),  # 10
        (83.181, 6.6, 1.5168),
        (-12.556, 0.95, 1.84666),
        (-26.233, 0.1, None),
        (-316.242, 2.98, 1.58913),
        (-19.836, 1.2, None),  # 15
        (INF, d16, None),
        (-36.587, 3.47, 1.81474),
        (-12.665, 1.0, 1.48749),
        (56.027, 4.55, None),
        (-13.575, 1.2, 1.8042),  # 20
        (-49.06, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6061187A/embodiment-1")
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
