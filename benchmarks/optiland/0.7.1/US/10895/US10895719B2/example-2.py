"""Projection zoom lens, 14 elements, 18.51 to 29.64 mm, f/1.49 to 1.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 0.93  # no value depends on it

POSITIONS = {  # d6, d11, d14, d16, d18, d23
    1: (13.384, 33.534, 2.873, 5.832, 1.83, 0.5),
    2: (3.747, 13.816, 26.709, 3.454, 5.922, 4.302),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-7.43, 1.814e-05, -3.054e-08, 4.119e-11, -3.544e-14, 2.399e-17, -6.586e-21),
    2: (-8.549, 1.763e-05, -3.378e-08, 4.712e-11, -4.347e-14, 3.962e-17, -1.602e-20),
    17: (-2.0, -1.502e-05, -9.047e-10, -8.308e-10, 2.517e-12, 1.44e-14, -2.073e-16),
    18: (0.552, -4.714e-06, -3.49e-09, -4.13e-10, -1.756e-12, 3.115e-14, -1.736e-16),
}  # fmt: skip


def rows(d6, d11, d14, d16, d18, d23):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (-30.936, 3.8, 1.50942),  # 1
        (-35.909, 0.4, None),
        (81.7, 2.0, 1.497),
        (22.983, 12.4, None),
        (-31.218, 1.2, 1.497),  # 5
        (118.382, d6, None),
        (176.013, 10.15, 1.834),
        (-29.894, 1.3, 1.84666),
        (-103.471, 0.2, None),
        (83.276, 4.32, 1.84666),  # 10
        (-298.531, d11, None),
        (63.555, 5.58, 1.7725),
        (-43.025, 1.1, 1.72825),
        (1804.821, d14, None),
        (-38.344, 1.0, 1.76182),  # 15
        (75.191, d16, None),
        (-217.035, 4.36, 1.7432),
        (-29.418, d18, None),
        (-32.019, 1.2, 1.69895),
        (34.78, 7.55, 1.497),  # 20
        (-41.769, 0.2, None),
        (87.938, 4.85, 1.80809),
        (-86.874, d23, None),
        (170.537, 5.17, 1.59522),
        (-55.33, 5.0, None),  # 25
        (INF, 28.82, 1.5163),
        (INF, 6.48, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10895719B2/example-2")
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
