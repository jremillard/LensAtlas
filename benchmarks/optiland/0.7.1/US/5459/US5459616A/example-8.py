"""Zoom lens, 6 elements, 39.33 to 77.2 mm, f/4.08 to 8. Optiland 0.7.1.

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

POSITIONS = {  # d9, d13
    1: (10.985, 10.400655),
    2: (6.326, 24.292991),
    3: (3.0, 43.75974),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (20.7285, 0.00018022, 1.8211e-06, -2.4109e-08, 1.3635e-09),
    10: (38.2266, 9.8006e-05, 4.7914e-07, 1.6619e-08, -2.7174e-10),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (19.0063, 2.0118, 1.6425),  # 1
        (38.564, 1.3087, None),
        (-22.9994, 1.2, 1.834),
        (107.0105, 3.9634, None),
        (17.3615, 4.0, 1.52542),  # 5
        (-21.9148, 0.2, None),
        (-45.5956, 1.7893, 1.49241),
        (-31.0525, 0.8, None),
        (INF, d9, None),
        (-59.254, 2.5, 1.49241),  # 10
        (-27.6428, 5.094, None),
        (-9.9, 1.6, 1.72916),
        (-38.8545, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5459616A/example-8")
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
