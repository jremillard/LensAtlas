"""Zoom lens, 8 elements, 31.32 to 147.43 mm, f/4.6 to 13.15. Optiland 0.7.1.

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

POSITIONS = {  # d4, d10, d14, d16
    1: (1.75, 3.0, 15.63, 6.386414),
    2: (27.5, 13.89, 2.0, 70.41317),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (10.941, -0.00012579, -2.2857e-06, 1.0563e-07, -3.4672e-09),
    14: (0.0, 5.2044e-05, 1.9721e-07, -4.2315e-09, 1.861e-10),
    16: (0.0, -6.6456e-05, 1.9593e-07, -6.6787e-10, 7.5104e-13),
}  # fmt: skip


def rows(d4, d10, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-962.538, 1.2, 1.65344),  # 1
        (19.419, 0.59, None),
        (20.145, 3.92, 1.64503),
        (-134.032, d4, None),
        (-138.479, 1.0, 1.881),  # 5
        (30.274, 1.83, 1.847),
        (235.322, 0.57, None),
        (16.458, 2.17, 1.57941),
        (171.685, 0.58, None),
        (INF, d10, None),  # 10
        (-34.037, 1.0, 1.85802),
        (51.207, 2.03, None),
        (48.447, 5.0, 1.487),
        (-9.455, d14, None),
        (-13.211, 1.75, 1.61258),  # 15
        (74.012, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6091901A/example-8")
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
print(json.dumps(out))
