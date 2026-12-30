"""Zoom lens, 13 elements, 4.743 to 32.255 mm, f/3.5 to 5.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.24  # no value depends on it

POSITIONS = {  # d7, d12, d15, d23, d25, d27
    1: (13.5791, 0.5649, 8.9628, 0.7341, 10.6326, 0.496952),
    2: (4.5571, 12.7541, 5.7956, 2.6617, 8.7051, 0.495675),
    3: (1.33, 20.7767, 1.0, 8.8286, 2.5382, 0.489131),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.00010539, -8.5696e-07, 6.5791e-09, -6.0994e-11),
    21: (0.0, 0.00097219, 1.612e-05, 4.4945e-07, 6.315e-08),
    24: (0.0, 0.00013588, -1.1496e-05, 5.2546e-07, -1.1494e-08),
}  # fmt: skip


def rows(d7, d12, d15, d23, d25, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (-7449.149, 0.7, 1.81474),  # 1
        (11.474, 2.89, None),
        (INF, 13.95, 1.90366),
        (INF, 0.1, None),
        (20.568, 1.23, 1.92286),  # 5
        (44.48, 0.6, 1.697),
        (15.893, d7, None),
        (64.918, 0.6, 1.84666),
        (14.063, 2.52, 1.72916),
        (-47.981, 0.1, None),  # 10
        (16.575, 2.09, 1.72916),
        (-122.416, d12, None),
        (-17.657, 0.6, 1.83481),
        (5.449, 1.0, 1.92286),
        (11.512, d15, None),  # 15
        (INF, 0.5, None),
        (6.85, 1.9, 1.65844),
        (166.553, 2.6, None),
        (17.304, 2.15, 1.497),
        (-6.595, 0.6, 1.80486),  # 20
        (-16.486, 1.05, None),
        (-10.589, 0.7, 1.90366),
        (45.686, d23, None),
        (55.258, 2.14, 1.53048),
        (-9.812, d25, None),  # 25
        (INF, 0.5, 1.5168),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7630139B2/example-5")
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
