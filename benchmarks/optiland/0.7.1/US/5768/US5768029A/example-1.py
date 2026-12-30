"""Zoom lens, 10 elements, 25.1 to 99.9 mm, f/4.52 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d16, d20
    1: (1.0709, 26.6226, 5.4703, 31.983),
    2: (11.5645, 10.9719, 2.2374, 47.513),
    3: (26.3321, 1.4517, 0.9673, 64.991),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 1.7242e-05, 4.033e-08, 3.7834e-10, 1.6198e-14),
    19: (0.0, -6.0612e-05, -2.2036e-07, 1.1638e-09, -9.5002e-12),
}  # fmt: skip


def rows(d3, d9, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (61.4439, 2.0, 1.84666),  # 1
        (39.2527, 5.924, 1.72916),
        (2220.0625, d3, None),
        (2485.2879, 1.2, 1.7725),
        (18.2763, 6.573, None),  # 5
        (-32.8877, 1.2, 1.7725),
        (88.2173, 0.2, None),
        (45.9271, 2.903, 1.84666),
        (-93.1287, d9, None),
        (INF, 1.0, None),  # 10
        (28.9392, 3.075, 1.51633),
        (-102.6988, 0.2, None),
        (20.1059, 2.892, 1.48749),
        (95.0748, 2.884, None),
        (-22.525, 1.2, 1.84666),  # 15
        (-84.5711, d16, None),
        (32.9624, 3.288, 1.65844),
        (-47.3011, 5.535, None),
        (158.6571, 1.2, 1.7725),
        (29.7141, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5768029A/example-1")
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
