"""Zoom lens, 6 elements, 36 to 77.6 mm, f/4.1 to 5.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13
    1: (30.04534, 48.93247),
    2: (3.84967, 80.69459),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -4.7942e-06, -1.1198e-08, -2.6899e-12, -4.1236e-13),
}  # fmt: skip


def rows(d4, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (80.8811, 1.6, 1.796681),  # 1
        (18.0272, 7.1307, None),
        (24.0548, 2.65, 1.860741),
        (33.8315, d4, None),
        (INF, 0.4, None),  # 5
        (25.4902, 3.65, 1.5168),
        (-72.8555, 0.1, None),
        (20.4526, 3.8, 1.56384),
        (909.5865, 0.65, None),
        (-66.7942, 6.5, 1.80384),  # 10
        (17.6263, 1.8, None),
        (-506.0917, 2.2, 1.67003),
        (-28.8896, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5452134A/embodiment-6")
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
