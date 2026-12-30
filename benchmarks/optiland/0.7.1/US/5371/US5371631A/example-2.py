"""Zoom lens, 9 elements, 21.01 to 34.99 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d14, d18
    1: (1.0, 10.606, 3.897478),
    2: (2.206, 5.098, 13.514645),
    3: (1.366, 1.0, 25.502443),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 1.082e-05, 7.0608e-09, 2.3884e-10),
    14: (0.0, 5.3561e-05, 1.3601e-07, 1e-09),
    16: (0.0, -2.5693e-05, 7.8095e-09, 1.6208e-09),
}  # fmt: skip


def rows(d7, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (102.2863, 2.048, 1.6516),  # 1
        (15.7687, 3.1, None),
        (23.668, 5.424, 1.69895),
        (381.9039, 2.147, None),
        (-79.2014, 1.839, 1.7555),  # 5
        (44.9416, 3.494, 1.788),
        (-105.1354, d7, None),
        (24.2789, 2.106, 1.6968),
        (-33.2704, 0.394, None),
        (-16.8552, 3.119, 1.5927),  # 10
        (32.5483, 0.47, None),
        (INF, 1.0, None),
        (70.9693, 3.409, 1.6968),
        (-14.6882, d14, None),
        (-27.0589, 2.579, 1.6583),  # 15
        (-16.3183, 3.312, None),
        (-11.625, 1.7, 1.6968),
        (-135.7542, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5371631A/example-2")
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
