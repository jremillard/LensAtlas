"""Zoom lens, 8 elements, 24.7 to 48.5 mm, f/3.6 to 4.6. Optiland 0.7.1.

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

POSITIONS = {  # d6, d16
    1: (21.3527, 41.1423),
    2: (9.1653, 51.4318),
    3: (1.0302, 64.9161),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 9.6783e-06, -1.5935e-08, 1.6728e-10, -2.5327e-13),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (45.81, 1.8, 1.713),  # 1
        (18.243, 5.75, None),
        (45.898, 1.8, 1.79668),
        (19.53, 7.5, None),
        (25.613, 2.95, 1.73038),  # 5
        (44.672, d6, None),
        (23.234, 3.75, 1.58144),
        (-59.924, 2.8, None),
        (19.882, 2.75, 1.5168),
        (65.539, 1.3, None),  # 10
        (-31.979, 6.0, 1.84666),
        (21.825, 1.3, None),
        (381.806, 2.2, 1.62588),
        (-32.643, 0.1, None),
        (-95.422, 2.4, 1.57501),  # 15
        (-22.599, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5329402A/embodiment-6")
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
