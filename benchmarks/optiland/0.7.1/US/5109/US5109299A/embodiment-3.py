"""Zoom lens, 7 elements, 41.425 to 77.191 mm, f/3.552 to 6.619. Optiland 0.7.1.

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
    1: (15.072, 7.533),
    2: (8.603, 21.818),
    3: (3.0, 44.874),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -1.7451e-05, 4.4891e-08, -1.2213e-09),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (20.6545, 3.0988, 1.6968),  # 1
        (477.6797, 1.4515, None),
        (-23.4282, 1.0613, 1.834),
        (38.3809, 3.8404, None),
        (-150.0055, 2.4903, 1.50137),  # 5
        (-16.3299, 0.15, None),
        (56.2737, 3.0, 1.6583),
        (-59.1896, 0.8, None),
        (INF, d9, None),
        (-67.9217, 2.8, 1.5005),  # 10
        (-21.1147, 0.22, None),
        (-36.7614, 1.2, 1.5005),
        (161.1736, 5.9516, None),
        (-12.8637, 1.6, 1.7725),
        (-26.49, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5109299A/embodiment-3")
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
