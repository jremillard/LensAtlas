"""Zoom lens, 7 elements, 29 to 77.5 mm, f/4.17 to 11.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (11.0, 8.1527),
    2: (2.1858, 54.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.09988128, 3.119895859718e-05, -1.913783299728e-07, 9.522636568739e-10, 5.660784551904e-12),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (11.89149, 1.45, 1.65664),  # 1
        (19.7022, 1.1168, None),
        (-16.15493, 2.75, 1.835),
        (8.6036, 0.0347, None),
        (8.6036, 3.2, 1.497),  # 5
        (-14.75095, 1.9, None),
        (25.68888, 3.2, 1.56778),
        (-13.57956, 0.8, None),
        (INF, d9, None),
        (-52.37345, 2.75, 1.77473),  # 10
        (-15.28631, 1.9751, None),
        (-11.86457, 0.8, 1.85),
        (-26.48354, 1.4152, None),
        (-14.59937, 0.8, 1.835),
        (-184.08599, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5986821A/embodiment-1")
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
