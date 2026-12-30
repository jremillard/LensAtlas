"""Zoom lens, 10 elements, 1 to 2.82532 mm, f/3.6 to 5.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d18, d19
    1: (1.57736, 0.0, 1.57698),
    2: (0.64659, 0.24272, 1.98962),
    3: (0.11582, 0.48545, 2.80274),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.85, 0.14522, 0.30159, -0.53659, 0.35744),
}  # fmt: skip


def rows(d7, d18, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (2.6812, 0.0825, 1.840421),  # 1
        (0.7476, 0.0015, 1.50803),
        (0.6291, 0.4223, None),
        (-7.9732, 0.0777, 1.6935),
        (2.8752, 0.0049, None),  # 5
        (1.4401, 0.1942, 1.79504),
        (24.2724, d7, None),
        (INF, 0.0243, None),
        (1.1005, 0.1505, 1.603001),
        (15.5934, 0.0049, None),  # 10
        (1.1748, 0.1311, 1.603001),
        (3.5567, 0.0049, None),
        (0.82, 0.2185, 1.5168),
        (-2.0555, 0.1117, 1.834),
        (0.6163, 0.0728, None),  # 15
        (1.9344, 0.0485, 1.772789),
        (0.6819, 0.2476, 1.51823),
        (-1.4145, d18, None),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5793536A/embodiment-2")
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
