"""Zoom lens, 13 elements, 36.0325 to 103.0097 mm, f/3.5 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d17, d23
    1: (1.4211, 14.9469, 8.8131, 41.8181),
    2: (12.2669, 8.8594, 7.4442, 51.6619),
    3: (22.9764, 2.8484, 7.0842, 60.1462),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -3.743e-06, -6.955e-08, 5.633e-10, -2.637e-12),
}  # fmt: skip


def rows(d5, d12, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (117.146, 1.5, 1.86074),  # 1
        (59.914, 7.3, 1.5186),
        (-129.995, 0.1, None),
        (34.324, 3.8, 1.6516),
        (58.817, d5, None),  # 5
        (48.701, 1.5, 1.67025),
        (12.637, 5.1, None),
        (-24.441, 1.1, 1.7481),
        (34.076, 2.3, 1.86074),
        (155.098, 0.1, None),  # 10
        (27.849, 1.9, 1.80458),
        (55.884, d12, None),
        (40.866, 3.5, 1.5186),
        (-42.729, 0.1, None),
        (22.791, 6.2, 1.50137),  # 15
        (-20.659, 3.0, 1.80384),
        (76.686, d17, None),
        (-10952.961, 4.5, 1.65844),
        (-23.332, 0.1, None),
        (79.5, 3.3, 1.6228),  # 20
        (-51.786, 2.4, None),
        (-19.555, 1.2, 1.79631),
        (-297.866, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5000551A/embodiment-9")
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
