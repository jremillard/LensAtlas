"""Zoom lens, 8 elements, 28.929 to 120.775 mm, f/4.96 to 15.45. Optiland 0.7.1.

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

POSITIONS = {  # d10, d16
    1: (13.02, 6.746473),
    2: (4.85, 36.448671),
    3: (0.89, 96.532083),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 0.000110273, 6.98781e-07, 3.49557e-09, -1.03744e-10),
    11: (-69.746, -6.60592e-05, 8.24293e-07, 4.54726e-09, 4.1401e-11),
}  # fmt: skip


def rows(d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-19.376, 2.73, 1.788),  # 1
        (194.662, 0.2, None),
        (27.589, 2.1, 1.68893),
        (1000.0, 0.99, None),
        (-57.736, 1.2, 1.8061),  # 5
        (22.625, 3.97, 1.497),
        (-19.36, 0.2, None),
        (25.498, 3.61, 1.48749),
        (-15.614, 1.0, None),
        (INF, d10, None),  # 10
        (-50.559, 2.0, 1.58423),
        (-38.11, 0.2, None),
        (-85.065, 2.3, 1.57501),
        (-38.068, 4.37, None),
        (-10.5, 1.6, 1.741),  # 15
        (-89.626, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6570716B2/example-8")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
