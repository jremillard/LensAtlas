"""Zoom lens, 8 elements, 36.2 to 102.6 mm, f/4.5 to 5.8. Optiland 0.7.1.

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

POSITIONS = {  # d6, d12, d17
    1: (43.72, 8.7, 53.007633),
    2: (17.82, 5.88, 71.73584),
    3: (2.0, 3.3, 103.699895),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, 2.2929e-05, 5.8241e-08, 1.0216e-10, 1.6065e-12),
}  # fmt: skip


def rows(d6, d12, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (59.248, 2.0, 1.7432),  # 1
        (38.191, 5.32, None),
        (297.036, 1.8, 1.713),
        (29.663, 3.88, None),
        (29.451, 3.71, 1.80518),  # 5
        (44.697, d6, None),
        (27.6, 2.77, 1.6968),
        (81.374, 0.1, None),
        (25.33, 2.92, 1.6583),
        (77.593, 0.98, None),  # 10
        (-250.083, 1.0, 1.76182),
        (40.015, d12, None),
        (INF, 1.0, None),
        (55.054, 3.01, 1.6935),
        (-63.78, 0.1, None),  # 15
        (143.141, 1.93, 1.62012),
        (34.384, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5434710A/embodiment-4")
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
