"""Projection lens with variable focal length, 8 elements, 1 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

POSITIONS = {  # d3, d8, d18
    1: (1.558, 0.162, -0.0004165697),
    2: (0.987, 0.424, -0.0002186057),
    3: (1.534, 0.162, -0.0004058381),
    4: (0.963, 0.424, -0.0002031765),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (0.0, 0.0069545, 0.059511, -0.72774, 1.5035, -1.0715, -0.98021, 1.9309, -0.88208),
}  # fmt: skip


def rows(d3, d8, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (6.945, 0.087, 1.6667),  # 1
        (1.205, 0.008, 1.5277),
        (1.089, d3, None),
        (2.754, 0.274, 1.8348),
        (-8.88, 1.112, None),  # 5
        (INF, 0.837, None),
        (4.477, 0.122, 1.755),
        (-2.657, d8, None),
        (-0.895, 0.054, 1.8052),
        (2.977, 0.106, None),  # 10
        (-1.245, 0.323, 1.755),
        (-1.101, 0.011, None),
        (5.764, 0.386, 1.497),
        (-1.151, 0.011, None),
        (2.076, 0.198, 1.7292),  # 15
        (21.412, 0.678, None),
        (INF, 1.205, 1.5163),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8270091B2/example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
