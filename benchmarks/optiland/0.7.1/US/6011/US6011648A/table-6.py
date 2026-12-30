"""Zoom lens, 3 elements, 36.1 to 58.5 mm, f/5.8 to 9.31. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d7
    1: (6.492, 13.476919),
    2: (3.965, 25.618211),
    3: (2.0, 40.936452),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -0.00051911, 7.2617e-06, -1.1519e-06, 2.3222e-08, -2.0128e-09, 1.7255e-10, 0.0),
    2: (0.0, 2.0926e-05, -1.7768e-06, 3.2896e-07, -1.5209e-08, -5.1511e-10, 4.6299e-11, 0.0),
    4: (0.0, 0.00017544, 5.0044e-07, 2.1106e-07, -1.4237e-09, -1.3854e-10, 2.2923e-12, 6.0774e-14),
    5: (0.0, -0.00010549, 3.8992e-06, -1.9686e-07, 1.936e-09, 4.7541e-11, -1.0787e-12, 0.0),
}  # fmt: skip


def rows(d3, d7):
    """Surfaces 1 to 7: radius, thickness, index."""
    return [
        (-48.073, 7.116, 1.493),  # 1
        (-8.067, 1.0, None),
        (INF, d3, None),
        (-17.119, 5.0, 1.62017),
        (-20.145, 3.4, None),  # 5
        (-6.688, 3.349, 1.67339),
        (-12.853, d7, None),  # 7
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6011648A/table-6")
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
