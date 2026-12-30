"""Zoom lens, 10 elements, 39.3 to 155.02 mm, f/4.5 to 12.5. Optiland 0.7.1.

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

POSITIONS = {  # d5, d14, d18
    1: (3.12, 17.65, 11.055824),
    2: (17.01, 5.39, 55.775161),
    3: (20.19, 2.3, 90.358155),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, 4.513e-05, -7.7045e-08, 1.4613e-09),
    15: (0.0, 3.912e-05, -4.2549e-08, 1.3687e-09),
}  # fmt: skip


def rows(d5, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-25.252, 2.0, 1.762),  # 1
        (199.328, 3.68, 1.51742),
        (-22.457, 0.1, None),
        (34.401, 3.69, 1.48749),
        (-88.478, d5, None),  # 5
        (-16.15, 1.5, 1.83481),
        (20.459, 3.75, 1.84666),
        (131.509, 0.1, None),
        (22.182, 2.6, 1.84666),
        (14.056, 2.58, 1.56883),  # 10
        (-42.251, 0.1, None),
        (99.714, 2.62, 1.58913),
        (-18.566, 1.0, None),
        (INF, d14, None),
        (-42.021, 2.32, 1.58547),  # 15
        (-21.663, 3.1, None),
        (-13.0, 2.0, 1.618),
        (81.676, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5793535A/embodiment-5")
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
