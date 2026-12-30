"""Zoom lens, 5 elements, 38.09 to 69.89 mm, f/5.49 to 10.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (10.61, 7.092289),
    2: (5.499, 20.029245),
    3: (1.63, 38.003976),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -5.2662e-05, -3.2023e-07, 1.047e-09, -4.545e-12),
    8: (0.0, 3.9428e-05, 7.9603e-07, -1.5022e-08, 1.3151e-10),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-19.5652, 2.0588, 1.7552),  # 1
        (-39.3687, 0.2, None),
        (37.3468, 10.3615, 1.51633),
        (-17.7613, 2.1758, None),
        (3962.9778, 2.9868, 1.60311),  # 5
        (-68.0992, 1.0, None),
        (INF, d7, None),
        (-120.0, 1.959, 1.60311),
        (-182.0, 8.4945, None),
        (-10.3856, 2.0911, 1.6968),  # 10
        (-23.2689, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5786945A/example-8")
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
