"""Zoom lens, 4 elements, 39.33 to 82 mm, f/4.6 to 9.5. Optiland 0.7.1.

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

POSITIONS = {  # d4, d8
    1: (15.726, 7.49),
    2: (7.642, 25.18),
    3: (2.048, 50.71),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-11.9084, -4.1878e-05, 5.1815e-08, -3.1952e-09, 1.9161e-11),
    3: (0.0, -8.9434e-06, 1.7428e-06, -9.1947e-08, 1.8648e-09),
    5: (-4.0045, 3.8524e-05, 1.8702e-06, -3.6648e-08, 1.6297e-10),
    6: (0.0, -1.7517e-06, 1.194e-06, -1.922e-08, 1.2961e-11),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (98.6731, 8.1577, 1.65446),  # 1
        (22.4632, 11.949, 1.52542),
        (-16.6693, 1.0, None),
        (INF, d4, None),
        (-61.0458, 2.9377, 1.54869),  # 5
        (-28.5374, 4.8461, None),
        (-11.1475, 1.5, 1.51633),
        (-157.8762, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5805352A/example-5")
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
