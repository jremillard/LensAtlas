"""Zoom lens, 8 elements, 8.9 to 26.699 mm, f/2.001 to 3.087. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.44  # no value depends on it

POSITIONS = {  # d2, d7, d8, d14, d16, d21
    1: (1.0, 20.729, 13.551, 8.547, 5.97, 1.999875),
    2: (13.278, 8.451, 8.628, 9.453, 9.988, 1.999317),
    3: (19.838, 1.892, 1.444, 8.71, 17.915, 1.997608),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -2.0185e-05, -1.0045e-07, 2.1313e-09, -1.7474e-11),
    9: (0.0, -5.7976e-05, 1.4379e-07, -2.0236e-09, 6.3183e-12),
}  # fmt: skip


def rows(d2, d7, d8, d14, d16, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (44.5313, 5.0, 1.49241),  # 1
        (235.4481, d2, None),
        (33.3406, 1.6, 1.7725),
        (10.562, 9.1557, None),
        (-25.617, 1.5, 1.48749),  # 5
        (54.361, 3.5, 1.80279),
        (-173.1864, d7, None),
        (INF, d8, None),
        (34.4931, 4.8, 1.49241),
        (-19.8304, 0.15, None),  # 10
        (10.4305, 4.7402, 1.603),
        (24.3138, 0.0772, None),
        (25.4055, 1.1165, 1.84666),
        (8.6566, d14, None),
        (34.8911, 4.0, 1.49241),  # 15
        (-21.9889, d16, None),
        (INF, 1.6, 1.5242),
        (INF, 2.63, 1.54425),
        (INF, 1.0, None),
        (INF, 1.0, 1.5),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6016228A/example-1")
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
