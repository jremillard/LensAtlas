"""Camera lens, 7 elements, 30.6 to 22.67 mm, f/2.88 to 4.05. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d10, d12
    1: (INF, 1.78, 20.65),
    2: (51.51, 8.16, 14.27),
    3: (20.396, 16.05, 6.38),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.46808e-06, -3.8984e-07, 5.33152e-09, -2.84776e-11),
    2: (-5.763, 0.000208526, -2.44925e-06, 2.31805e-08, -1.07958e-10),
    9: (0.0, -2.5104e-05, -3.08365e-08, 1.04837e-09, -3.2445e-11),
    10: (0.0, 4.3524e-05, 1.2655e-07, -1.40153e-09, -1.40823e-11),
    11: (0.0, 6.8882e-05, -1.18294e-06, 7.63911e-09, -8.60382e-12),
    12: (0.0, 7.52909e-05, -1.42844e-06, 1.06381e-08, -2.32046e-11),
}  # fmt: skip


def rows(d10, d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-44.446, 1.2, 1.58913),  # 1
        (14.422, 4.19, None),
        (29.896, 4.0, 1.762),
        (-29.896, 7.73, None),
        (INF, 7.5, None),  # 5
        (-11.586, 1.0, 1.78472),
        (-136.109, 3.5, 1.79952),
        (-16.571, 0.1, None),
        (31.265, 5.17, 1.497),
        (-15.837, d10, None),  # 10
        (-116.043, 1.0, 1.53071),
        (18.443, d12, None),
        (-672.762, 3.05, 1.91082),
        (-42.321, 17.03, None),
        (INF, 6.08, 1.51633),  # 15
        (INF, 0.75, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9791677B2/table-4")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_3"] = focus(lens)
print(json.dumps(out))
