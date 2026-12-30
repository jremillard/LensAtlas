"""Zoom lens, 6 elements, 36.01 to 68.99 mm, f/3.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (11.33, 11.011929),
    2: (7.43, 23.788887),
    3: (4.7, 40.922198),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (6.2716, -0.00017642, 2.4266e-07, 0.0),
    3: (0.81811, 9.3811e-05, -4.8503e-07, 0.0),
    8: (0.0, 7.899e-05, 1.0881e-07, 7.2483e-09),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-50.0, 1.5, 1.583),  # 1
        (-251.018, 1.5, None),
        (-12.236, 1.5, 1.583),
        (-11.911, 3.0, None),
        (34.631, 0.8, 1.62004),  # 5
        (15.016, 3.0, 1.48749),
        (-13.879, d7, None),
        (-43.87, 2.86, 1.583),
        (-24.496, 4.45, None),
        (-9.671, 1.2, 1.713),  # 10
        (-52.563, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5418647A/example-7")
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
