"""Zoom lens, 12 elements, 7.689 to 33.064 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.38  # no value depends on it

POSITIONS = {  # d5, d10, d13, d19, d21, d25
    1: (1.0, 13.998, 6.67, 3.688, 2.209, 2.314343),
    2: (7.772, 7.205, 3.453, 4.501, 5.959, 0.972569),
    3: (13.945, 1.053, 1.0, 3.66859, 9.20647, 0.964446),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.269, -3.464e-06, -2.33e-09, -1.572e-10, 5.415e-13),
    6: (342.566, 6.456e-05, -6.388e-07, 3.854e-09, -8.387e-11),
    12: (-2.213, 0.0001125, -2.702e-06, 1.473e-07, -5.625e-09),
    14: (-1.535, -7.893e-05, 7.904e-07, -5.165e-08, 8.763e-10),
    20: (-0.886, -1.084e-05, -2.426e-06, 1.491e-07, -1.923e-09),
}  # fmt: skip


def rows(d5, d10, d13, d19, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (39.503, 1.2, 1.84666),  # 1
        (21.996, 1.698, 1.62041),
        (30.197, 0.1, None),
        (17.527, 3.047, 1.72916),
        (200.671, d5, None),  # 5
        (155.019, 0.8, 1.834),
        (6.861, 2.456, None),
        (-16.851, 0.8, 1.48749),
        (9.243, 2.0, 1.80518),
        (83.105, d10, None),  # 10
        (INF, 1.0, None),
        (11.21, 1.377, 1.48749),
        (37.911, d13, None),
        (9.969, 2.748, 1.48749),
        (-19.173, 0.1, None),  # 15
        (13.122, 0.809, 1.84666),
        (8.048, 1.989, 1.5168),
        (17.504, 1.001, 1.8061),
        (7.528, d19, None),
        (10.939, 5.033, 1.48749),  # 20
        (59.964, d21, None),
        (INF, 0.927, 1.54892),
        (INF, 0.8, None),
        (INF, 0.5, 1.5),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6924938B2/example-4")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
