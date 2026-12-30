"""Zoom lens, 4 elements, 39.18 to 101.99 mm, f/4 to 8.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d8
    1: (4.02, 19.46, 8.83),
    2: (12.71, 10.77, 29.76),
    3: (16.79, 6.69, 50.42),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -4.48935e-06, 1.07166e-08, -1.447e-11),
    5: (0.0, -0.000146059, -1.73594e-07, -2.47105e-08),
    6: (0.0, -3.26389e-05, -6.76378e-07, 1.50118e-08),
    8: (0.0, -2.3804e-05, -4.75656e-08, -1.61289e-10),
}  # fmt: skip


def rows(d4, d6, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (-41.458, 1.5, 1.80518),  # 1
        (-86.809, 3.12, None),
        (19.566, 4.65, 1.48749),
        (-474.488, d4, None),
        (-24.839, 7.0, 1.56907),  # 5
        (-13.422, d6, None),
        (-14.767, 1.5, 1.72916),
        (-97.699, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5434711A/example-1")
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
