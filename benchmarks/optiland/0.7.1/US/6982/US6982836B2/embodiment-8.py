"""Zoom lens, 12 elements, 5.94 to 56.6 mm, f/2.8 to 3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d12, d15, d20, d22
    1: (1.04, 22.65, 13.07, 0.8, 5.49),
    2: (12.97, 10.72, 9.35, 4.52, 5.49),
    3: (21.24, 2.45, 12.65, 1.22, 5.49),
}

ASPHERES = {  # surface: K, A4, A6
    13: (-1.0, 1.1048e-05, 0.0),
    16: (-1.0, -6.3958e-05, -1.0148e-07),
}  # fmt: skip


def rows(d5, d12, d15, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (56.804, 1.4, 1.84666),  # 1
        (28.04, 5.83, 1.48749),
        (-125.705, 0.1, None),
        (25.307, 4.04, 1.7725),
        (90.627, d5, None),  # 5
        (72.399, 0.9, 1.883),
        (7.728, 2.61, None),
        (-16.628, 3.45, 1.84666),
        (-6.057, 0.9, 1.883),
        (49.892, 0.29, None),  # 10
        (22.629, 1.85, 1.65446),
        (-74.164, d12, None),
        (12.902, 2.46, 1.43426),
        (-13.82, 0.9, 1.62588),
        (-43.931, d15, None),  # 15
        (15.88, 3.0, 1.58913),
        (-36.236, 5.23, None),
        (16.498, 1.0, 1.84666),
        (6.824, 3.0, 1.51742),
        (22.141, d20, None),  # 20
        (INF, 1.7, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6982836B2/embodiment-8")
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
