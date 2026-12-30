"""Zoom lens, 12 elements, 5.86 to 61.84 mm, f/2.07 to 2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 0.29  # no value depends on it

POSITIONS = {  # d5, d11, d15, d18, d22
    1: (0.5, 17.6, 4.46, 7.48, 2.014742),
    2: (9.5, 8.6, 1.78, 10.16, 1.973439),
    3: (15.5, 2.6, 9.94, 2.0, 2.087609),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (2.2772, 0.00018863, -6.0059e-06, 3.9695e-07, -7.4531e-09),
    18: (-0.67699, 2.4497e-05, -1.8724e-07, -3.9747e-09, -2.4862e-10),
    20: (-3.8993, -1.3676e-06, -2.3742e-06, 9.7103e-08, -1.7929e-10),
}  # fmt: skip


def rows(d5, d11, d15, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (26.617, 1.0, 1.84666),  # 1
        (16.42, 5.1, 1.6968),
        (167.152, 0.15, None),
        (20.563, 2.4, 1.6968),
        (43.804, d5, None),  # 5
        (35.198, 0.6, 1.7725),
        (6.122, 2.7, None),
        (-11.795, 0.6, 1.7725),
        (11.795, 1.0, None),
        (14.48, 1.6, 1.84666),  # 10
        (-139.973, d11, None),
        (17.915, 1.9, 1.58913),
        (-43.841, 0.9, None),
        (-14.261, 1.4, 1.583),
        (-15.673, d15, None),  # 15
        (17.953, 0.7, 1.84666),
        (8.078, 4.6, 1.62299),
        (-19.084, d18, None),
        (-20.0, 1.4, 1.492),
        (-17.714, 1.32, None),  # 20
        (INF, 4.9, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5414562A/example-2")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
