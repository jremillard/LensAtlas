"""Zoom lens, 5 elements, 39.3 to 130.8 mm, f/4.5 to 10.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (20.0, 7.410547),
    2: (9.97, 35.984243),
    3: (4.3, 89.876046),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.400167, -0.000122951, -2.2575e-06, 3.06558e-09, 0.0, 0.0),
    4: (-0.0329757, -4.28967e-05, -2.26073e-06, 1.53807e-08, 0.0, 0.0),
    7: (72.5, 4.23788e-05, -2.59511e-07, 1.48436e-08, -1.96759e-10, 8.66872e-13),
    8: (0.640464, -2.26078e-05, -1.26874e-07, -1.29819e-09, 2.18638e-11, -4.30313e-13),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (INF, 1.2, 1.84666),  # 1
        (79.072, 1.2, None),
        (21.126, 2.0, 1.583),
        (20.389, 3.87, None),
        (188.582, 6.0, 1.51633),  # 5
        (-13.697, d6, None),
        (-88.106, 4.5, 1.497),
        (-21.508, 3.45, None),
        (-11.562, 1.5, 1.713),
        (-128.347, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5777800A/example-6")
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
