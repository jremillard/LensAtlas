"""Zoom lens, 5 elements, 2.38 to 6.71 mm, f/2.97 to 5.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.12  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (5.14929, 2.44306, 0.72975),
    2: (0.5365, 7.37249, 0.72975),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    1: (0.0, 0.0, 0.004208, 0.00014887, -0.00011873, 1.8007e-05),
    6: (-1.9643, 0.0, -0.0048059, 0.0079972, -0.0073921, 0.0022593),
    8: (0.0, -1.0149e-06, -1.0505e-07, -1.5937e-07, -1.9937e-08, 1.4122e-07),
    11: (15.8196, 0.0, -0.00718, 0.00106, -0.00017395, -1.2324e-05),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (278.4089, 0.4, 1.83481),  # 1
        (2.18598, 0.8, None),
        (3.03431, 0.8, 1.80518),
        (7.1981, d4, None),
        (INF, 0.2, None),  # 5
        (3.03744, 0.8, 1.7725),
        (-12.63804, 0.0, 10001.0),
        (-12.63804, 0.05, None),
        (3.49472, 0.8, 1.72047),
        (1.6437, d10, None),  # 10
        (10.36775, 0.8, 1.58313),
        (-5.41266, 0.2, None),
        (INF, 1.2, 1.54437),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7075734B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
