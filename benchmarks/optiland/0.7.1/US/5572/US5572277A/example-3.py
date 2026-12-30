"""Zoom lens, 10 elements, 3 to 36 mm, f/1.81 to 2.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.15  # no value depends on it

POSITIONS = {  # d5, d10, d11, d16, d18, d23
    1: (0.6, 10.303, 7.833, 0.8, 1.729, 1.269943),
    2: (7.816, 4.21, 1.733, 1.591, 7.039, 1.269322),
    3: (25.382, 1.8, 1.5, 3.055, 5.807, 1.270228),
}

ASPHERES = {  # surface: K, A4, A6
    12: (0.0, -0.00022878, -3.2297e-06),
    17: (0.0, -0.00053914, -1.8169e-05),
}  # fmt: skip


def rows(d5, d10, d11, d16, d18, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (37.5685, 1.0005, 1.80518),  # 1
        (21.0977, 4.1763, 1.6968),
        (568.2017, 0.15, None),
        (33.1352, 1.6023, 1.6968),
        (57.4032, d5, None),  # 5
        (40.9868, 0.7, 1.72916),
        (4.7744, 3.5737, None),
        (-12.1975, 0.7, 1.48749),
        (7.2811, 1.7049, 1.84666),
        (16.9962, d10, None),  # 10
        (INF, d11, None),
        (7.3259, 2.4197, 1.6779),
        (22.9132, 0.15, None),
        (11.3567, 0.75, 1.84666),
        (5.4643, 4.4044, 1.48749),  # 15
        (-13.099, d16, None),
        (7.7285, 1.0, 1.51633),
        (10.0613, d18, None),
        (INF, 1.6, 1.5242),
        (INF, 2.9, 1.54771),  # 20
        (INF, 1.2, None),
        (INF, 0.75, 1.48749),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5572277A/example-3")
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
