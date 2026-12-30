"""Zoom lens, 8 elements, 10.25 to 29.3 mm, f/3.45 to 6.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.51  # no value depends on it

POSITIONS = {  # d6, d15, d17
    1: (21.28331, 14.88615, 0.499832),
    2: (8.56838, 22.33322, 0.499654),
    3: (0.99723, 35.00908, 0.499164),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.7795, 4.0545e-05, 1.2006e-06, -1.4453e-08, 1.1126e-10),
    15: (1.552, 0.00017384, 3.5855e-06, -7.3202e-08, 1.0582e-10),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (33.9338, 1.0, 1.8061),  # 1
        (9.3127, 5.5, None),
        (68.3135, 1.0, 1.6968),
        (19.4424, 3.7692, None),
        (20.5521, 2.2, 1.84666),  # 5
        (46.8811, d6, None),
        (17.0367, 1.55, 1.816),
        (156.4657, 1.0, None),
        (INF, 1.0, None),
        (14.9457, 2.7457, 1.755),  # 10
        (-38.7806, 2.0, 2.00069),
        (74.0649, 2.0, None),
        (-100.0, 1.0, 1.883),
        (7.7525, 3.8, 1.497),
        (-19.9443, d15, None),  # 15
        (INF, 3.0, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8477427B2/example-6")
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
