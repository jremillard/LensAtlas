"""Zoom lens, 12 elements, 28.798 to 82.5 mm, f/3.71 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d19, d22
    1: (53.2968, 0.5, 20.4, 42.69745),
    2: (17.5403, 5.7138, 16.9199, 52.705901),
    3: (1.0, 12.3317, 4.0561, 65.893601),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.596e-06, 2.166e-09, -4.935e-12, 1.401e-14),
    20: (0.0, -2.644e-06, 2.816e-09, -1.579e-12, -3.62e-15),
}  # fmt: skip


def rows(d6, d13, d19, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (61.0224, 1.0, 1.80411),  # 1
        (25.8275, 9.5991, None),
        (179.6222, 1.0, 1.48749),
        (32.4922, 2.8439, None),
        (34.3796, 4.3782, 1.86074),  # 5
        (53.2985, d6, None),
        (49.2121, 2.8044, 1.48749),
        (354.541, 0.1, None),
        (48.1226, 4.2785, 1.48749),
        (-62.258, 0.1, None),  # 10
        (33.8694, 4.5046, 1.48749),
        (-56.7505, 1.0, 1.86074),
        (257.2868, d13, None),
        (INF, 0.6, None),
        (32.9818, 2.282, 1.86074),  # 15
        (-371.7484, 1.0, 1.58144),
        (27.7177, 1.3386, None),
        (-114.6883, 1.0, 1.80454),
        (25.2292, d19, None),
        (74.2932, 1.0, 1.86074),  # 20
        (41.2352, 7.5636, 1.6228),
        (-44.8827, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5663835A/embodiment-1")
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
