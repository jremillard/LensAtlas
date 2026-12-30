"""Zoom lens, 9 elements, 1 to 3.559 mm, f/2.14 to 4.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d16, d20
    1: (4.45305, 0.55151, 0.589111),
    2: (1.60239, 2.15459, 0.589133),
    3: (0.4206, 4.51993, 0.589171),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0107998, -0.00144312, 0.000180087),
    18: (0.0, 0.0385952, -0.021645, 0.0094123),
}  # fmt: skip


def rows(d6, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (7.1958, 0.2203, 1.80411),  # 1
        (1.7074, 0.8474, None),
        (-9.4057, 0.1864, 1.80411),
        (2.9519, 0.1695, None),
        (3.1662, 0.5423, 1.84666),  # 5
        (-29.2772, d6, None),
        (INF, 0.1695, None),
        (6.2712, 0.5084, 1.835),
        (-9.6191, 0.0339, None),
        (1.9296, 0.6779, 1.67003),  # 10
        (-4.1119, 0.7627, 1.84666),
        (1.5233, 0.2542, None),
        (6.7094, 0.4237, 1.6727),
        (-8.8116, 0.0339, None),
        (5.2908, 0.4237, 1.713),  # 15
        (12.3765, d16, None),
        (6.7793, 0.4237, 1.66547),
        (-5.7643, 0.1695, None),
        (INF, 0.5661, 1.4585),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6304389B1/embodiment-3")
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
