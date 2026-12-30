"""Zoom lens, 8 elements, 36.1 to 68 mm, f/4.5 to 8.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (6.25, 9.65),
    2: (3.8, 21.01),
    3: (2.11, 35.71),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 4.4832392e-05, -1.4375166e-07, 4.0975466e-08),
    10: (0.0, 8.4290202e-05, 8.3688793e-07, 4.2091055e-09),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (17.13, 1.65, 1.713),  # 1
        (29.623, 1.44, None),
        (-16.542, 1.4, 1.783),
        (-54.538, 1.74, None),
        (-953.405, 2.15, 1.51742),  # 5
        (-16.088, 0.1, None),
        (87.9, 3.05, 1.57501),
        (-8.84, 1.5, 1.84666),
        (-14.882, d9, None),
        (-29.436, 2.49, 1.68893),  # 10
        (-14.413, 2.04, None),
        (-9.697, 1.35, 1.7725),
        (-35.161, 3.82, None),
        (-10.0, 1.43, 1.7725),
        (-17.141, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5353162A/example-2")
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
