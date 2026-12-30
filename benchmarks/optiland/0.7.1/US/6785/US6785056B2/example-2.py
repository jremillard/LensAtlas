"""Zoom lens, 8 elements, 4.50859 to 12.89685 mm, f/2.5234 to 4.5401. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.23  # no value depends on it

POSITIONS = {  # d6, d12, d14
    1: (13.23777, 1.82131, 1.2),
    2: (4.60124, 3.84703, 5.08615),
    3: (1.5, 8.2083, 9.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.0003163, -1.1384e-05, 4.5936e-07),
    8: (0.0, -0.0008382, 1.6127e-05, -3.4324e-06),
    15: (0.0, -9.4093e-05, 2.491e-05, -3.0519e-07),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (12.0547, 0.7, 1.7725),  # 1
        (5.3746, 2.1, None),
        (-110.7152, 1.1, 1.6935),
        (26.5615, 0.2, None),
        (7.9348, 1.6, 1.84666),  # 5
        (10.5244, d6, None),
        (INF, 1.2, None),
        (5.9452, 1.7, 1.8061),
        (-27.4015, 0.2, None),
        (12.7674, 1.5, 1.7725),  # 10
        (184.0467, 0.6, 1.84666),
        (4.0178, d12, None),
        (-70.2155, 1.5, 1.48749),
        (-9.1337, d14, None),
        (7.5302, 1.5, 1.48749),  # 15
        (50.0, 0.5, None),
        (INF, 1.6, 1.54771),
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),
        (INF, 1.2094, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6785056B2/example-2")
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
