"""Zoom lens, 12 elements, 6.9 to 65.6 mm, f/2.88 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.35  # no value depends on it

POSITIONS = {  # d5, d13, d18, d20, d22
    1: (0.6, 23.69, 10.67, 7.91, 0.595836),
    2: (13.67, 10.62, 4.81, 13.77, 0.60464),
    3: (21.69, 2.6, 9.95, 8.63, 0.564786),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -0.00014998, -1.3336e-05, 3.3487e-07, -1.7894e-08),
    14: (0.0, -0.0001491, 1.6548e-06, -2.1605e-08, 0.0),
    15: (0.0, 8.2952e-05, 2.7104e-06, -4.4326e-08, 0.0),
    19: (0.0, 8.5816e-05, 5.9896e-06, -5.6888e-08, 0.0),
    20: (0.0, 0.00016456, 8.2568e-06, -9.7844e-08, 0.0),
}  # fmt: skip


def rows(d5, d13, d18, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (48.624, 1.1, 1.846),  # 1
        (24.033, 4.6, 1.497),
        (-532.076, 0.2, None),
        (23.285, 3.1, 1.835),
        (72.709, d5, None),  # 5
        (50.458, 0.8, 1.883),
        (5.841, 0.05, 1.513),
        (5.503, 3.09, None),
        (-15.246, 0.6, 1.835),
        (92.983, 0.2, None),  # 10
        (15.745, 2.05, 1.805),
        (-15.745, 0.6, 1.729),
        (-135.773, d13, None),
        (10.341, 3.09, 1.583),
        (-19.776, 3.02, None),  # 15
        (16.366, 1.46, 1.497),
        (-737.277, 0.6, 1.846),
        (8.924, d18, None),
        (12.578, 2.36, 1.516),
        (-61.875, d20, None),  # 20
        (INF, 1.6, 1.516),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8462441B2/example-1")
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
