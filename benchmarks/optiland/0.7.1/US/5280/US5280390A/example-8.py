"""Zoom lens, 9 elements, 25.9 to 48.7 mm, f/3.9 to 7.3. Optiland 0.7.1.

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

POSITIONS = {  # d11, d17
    1: (7.978, 8.825063),
    2: (1.972, 35.867487),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 9.4263001e-05, 5.4581618e-07, -2.4459758e-09),
}  # fmt: skip


def rows(d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (1443.794, 1.4, 1.834),  # 1
        (11.812, 2.772, None),
        (67.472, 3.916, 1.58144),
        (-194.81, 0.2, None),
        (15.316, 2.858, 1.71736),  # 5
        (60.943, 4.903, None),
        (19.762, 3.619, 1.48749),
        (-10.49, 1.37, 1.84666),
        (-17.287, 2.149, None),
        (-21.898, 1.4, 1.58913),  # 10
        (-15.336, d11, None),
        (-17.425, 2.405, 1.80518),
        (-12.709, 3.121, None),
        (-11.727, 1.35, 1.834),
        (-20.27, 1.83, None),  # 15
        (-12.933, 1.4, 1.834),
        (-37.75, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5280390A/example-8")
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
