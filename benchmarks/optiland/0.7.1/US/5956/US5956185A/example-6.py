"""Zoom lens, 11 elements, 39.146 to 86.952 mm, f/2.9 to 5.78. Optiland 0.7.1.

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

POSITIONS = {  # d4, d15, d21
    1: (1.007, 15.141, 7.794),
    2: (15.019, 1.0, 52.082),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (1.03482375, 5.413655229e-05, 7.125278172e-08, 2.13321541e-09, -8.454640613e-12),
}  # fmt: skip


def rows(d4, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (-26.54, 1.82, 1.7552),  # 1
        (-42.5, 0.1, None),
        (1140.3, 2.06, 1.497),
        (-30.48, d4, None),
        (INF, 3.87, None),  # 5
        (-34.954, 0.8, 1.6228),
        (10.0, 4.58, 1.81474),
        (106.232, 1.72, None),
        (-31.538, 3.91, 1.69895),
        (-91.1, 0.15, None),  # 10
        (469.1, 2.87, 1.6968),
        (-27.39, 0.12, None),
        (-331.57, 5.14, 1.497),
        (-11.925, 1.08, 1.84666),
        (-17.888, d15, None),  # 15
        (-1215.0, 2.64, 1.84666),
        (-45.0, 0.47, None),
        (-199.67, 1.4, 1.8042),
        (42.797, 6.62, None),
        (-19.423, 1.5, 1.8042),  # 20
        (-51.006, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5956185A/example-6")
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
