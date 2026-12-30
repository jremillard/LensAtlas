"""Zoom lens, 6 elements, 39 to 68 mm, f/4.09 to 7.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (12.2358, 12.911638),
    2: (8.4224, 23.913998),
    3: (4.8437, 41.91845),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.0, 3.456e-05, 9.885e-07, -1.326e-08, 1.499e-10),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (14.141, 2.0, 1.54814),  # 1
        (49.596, 1.45, None),
        (-13.789, 1.2, 1.79631),
        (16.887, 4.3, 1.5168),
        (-11.932, 0.1, None),  # 5
        (44.929, 2.3, 1.51823),
        (-24.795, d7, None),
        (-29.709, 2.1, 1.81474),
        (-18.512, 3.6, None),
        (-9.681, 1.2, 1.6968),  # 10
        (-53.162, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5227920A/embodiment-11")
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
