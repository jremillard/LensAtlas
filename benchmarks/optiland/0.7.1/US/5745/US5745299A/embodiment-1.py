"""Zoom lens, 9 elements, 39.1 to 126.1 mm, f/4.8 to 10.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d6, d11, d16
    1: (2.0558, 3.1433, 13.7935, 8.794028),
    2: (13.3436, 3.3433, 6.0523, 31.57532),
    3: (22.0182, 4.1433, 1.1607, 70.21103),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.14332, 4.02717e-07, -1.48846e-07, 2.6298e-09, -1.92158e-11),
    11: (-0.41752, 4.64294e-05, 5.27129e-07, -2.09743e-08, 2.97115e-10),
    14: (8.76917, -5.67625e-05, 2.42259e-07, -2.64852e-09, 1.00096e-11),
}  # fmt: skip


def rows(d5, d6, d11, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (22.025, 3.7, 1.84666),  # 1
        (15.153, 0.328, None),
        (12.942, 0.44, 1.52725),
        (14.406, 2.736, 1.54814),
        (24.7, d5, None),  # 5
        (INF, d6, None),
        (-9.09, 1.4, 1.7995),
        (-13.217, 0.1, None),
        (49.334, 4.608, 1.48749),
        (-9.538, 0.2, 1.52725),  # 10
        (-11.054, d11, None),
        (-73.113, 3.692, 1.68893),
        (-22.331, 0.2, 1.52725),
        (-38.186, 2.689, None),
        (-13.701, 1.6, 1.6968),  # 15
        (532.222, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5745299A/embodiment-1")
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
