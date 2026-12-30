"""Zoom lens, 5 elements, 39.19 to 102 mm, f/4 to 8.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d9
    1: (4.02, 14.08, 12.623077),
    2: (9.86, 8.22, 34.013498),
    3: (12.55, 5.53, 55.42689),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 5.16051e-06, -2.76735e-08, 6.20461e-10),
    2: (0.0, 1.51644e-05, -3.1647e-08, 9.0435e-10),
    5: (0.0, -0.000237346, -1.96777e-06, -4.43798e-08),
    7: (0.0, -5.351e-06, -5.1536e-08, 4.84101e-09),
    8: (0.0, 7.03969e-05, 1.37935e-06, -3.92132e-09),
    9: (0.0, -2.51051e-06, 2.90215e-07, -1.64928e-09),
}  # fmt: skip


def rows(d4, d7, d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (-119.743, 1.5, 1.58547),  # 1
        (86.164, 2.4, None),
        (14.695, 4.27, 1.48749),
        (165.302, d4, None),
        (-19.702, 1.5, 1.744),  # 5
        (485.91, 5.4, 1.56883),
        (-9.399, d7, None),
        (-11.193, 1.5, 1.72916),
        (-53.182, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5434711A/example-8")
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
