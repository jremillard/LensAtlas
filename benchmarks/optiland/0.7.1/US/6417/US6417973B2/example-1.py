"""Zoom lens, 7 elements, 4.505 to 12.89 mm, f/2.501 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.23  # no value depends on it

POSITIONS = {  # d5, d11, d13, d18
    1: (13.21884, 2.16583, 0.76457, 1.202438),
    2: (4.97007, 7.95914, 0.59671, 1.195931),
    3: (2.0, 13.39659, 0.59784, 1.191839),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.00097049, 1.6918e-08, -1.9046e-06),
    7: (0.0, -0.00032379, -3.5165e-07, -1.0605e-06),
    11: (0.0, 0.0020613, 8.677e-05, 7.3857e-06),
}  # fmt: skip


def rows(d5, d11, d13, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-299.4763, 0.8, 1.8061),  # 1
        (10.7304, 0.8, 1.6935),
        (5.0005, 2.3163, None),
        (9.8142, 1.0491, 1.84666),
        (24.5391, d5, None),  # 5
        (INF, 1.0, None),
        (5.1442, 4.9417, 1.8061),
        (-24.5946, 0.5, 1.84666),
        (3.5926, 0.2907, None),
        (4.2678, 1.1213, 1.6935),  # 10
        (17.426, d11, None),
        (32.3232, 1.3472, 1.8061),
        (-16.8384, d13, None),
        (INF, 0.8, 1.51633),
        (INF, 1.5, 1.54771),  # 15
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6417973B2/example-1")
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
