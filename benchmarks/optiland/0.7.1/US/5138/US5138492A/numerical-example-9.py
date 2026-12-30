"""Video lens, 10 elements, 1 to 5.7 mm, f/1.8 to 2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d19
    1: (0.15, 1.87, 0.83, 0.553518),
    2: (1.3, 0.72, 0.35, 1.037788),
    3: (1.79, 0.23, 0.83, 0.5474047),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.052154, 0.0017118, -0.014258),
    17: (0.0, -0.015148, 0.034412, -0.18104),
}  # fmt: skip


def rows(d5, d10, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (9.8982, 0.1405, 1.80518),  # 1
        (2.8504, 0.5785, 1.60311),
        (-11.1889, 0.0331, None),
        (2.3667, 0.3554, 1.804),
        (7.1765, d5, None),  # 5
        (11.918, 0.0826, 1.883),
        (0.8058, 0.3705, None),
        (-1.2237, 0.0826, 1.51742),
        (1.2237, 0.281, 1.84666),
        (-173.157, d10, None),  # 10
        (INF, 0.2, None),
        (1.6567, 0.4793, 1.58313),
        (-9.0234, d13, None),
        (2.5048, 0.0826, 1.84666),
        (1.0645, 0.0462, None),  # 15
        (1.2669, 0.6198, 1.58313),
        (-2.1958, 0.8264, None),
        (INF, 1.0744, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5138492A/numerical-example-9")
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
