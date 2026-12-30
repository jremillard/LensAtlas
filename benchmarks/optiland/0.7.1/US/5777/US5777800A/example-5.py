"""Zoom lens, 5 elements, 39.2 to 130.8 mm, f/3.5 to 11.7. Optiland 0.7.1.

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
    1: (18.86, 7.882718),
    2: (9.55, 36.010797),
    3: (4.3, 88.881136),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.762874, -5.02401e-05, -1.26168e-06, -6.80593e-09, 0.0, 0.0),
    4: (0.738967, 2.8299e-05, -1.06145e-06, 3.28344e-10, 0.0, 0.0),
    6: (-0.0646758, 5.84131e-06, -4.92749e-08, -1.95099e-09, 1.8714e-11, 0.0),
    7: (23.5393, 3.76129e-05, 8.77387e-08, -4.55474e-09, 5.92565e-11, -2.13319e-13),
    8: (1.4678, -1.3561e-05, 2.04168e-07, -7.84493e-09, 6.2748e-11, -2.23734e-13),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (INF, 1.2, 1.84666),  # 1
        (69.444, 1.2, None),
        (21.126, 2.0, 1.583),
        (20.389, 5.16, None),
        (175.758, 6.0, 1.51633),  # 5
        (-13.342, d6, None),
        (-81.117, 4.0, 1.497),
        (-28.07, 4.68, None),
        (-12.468, 1.5, 1.713),
        (-121.417, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5777800A/example-5")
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
