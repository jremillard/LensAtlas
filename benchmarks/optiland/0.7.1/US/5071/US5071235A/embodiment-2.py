"""Zoom lens, 4 elements, 36 to 49 mm, f/5.6 to 7.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8
    1: (21.5, 10.349912),
    2: (14.8, 26.319696),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (3.69373, 1.5664e-05, -5.81988e-09, 5.35799e-14, 1.16529e-18),
    3: (2.01413, -1.90739e-05, 3.03073e-09, -2.45431e-14, -4.57696e-19),
    4: (19.8782, 2.33857e-05, -4.16131e-10, -1.80062e-15, 1.09292e-20),
}  # fmt: skip


def rows(d6, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (86.825, 0.8, 1.587),  # 1
        (13.855, 0.5, None),
        (10.423, 2.5, 1.492),
        (23.505, 4.0, None),
        (-56.928, 5.5, 1.713),  # 5
        (-13.458, d6, None),
        (-24.339, 1.0, 1.6727),
        (323.36, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5071235A/embodiment-2")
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
print(json.dumps(out))
