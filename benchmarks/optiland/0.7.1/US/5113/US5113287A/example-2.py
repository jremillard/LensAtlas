"""Zoom lens, 8 elements, 39 to 83 mm, f/3.2 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (13.74, 8.21769),
    2: (3.81, 48.55958),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -5.1e-06, 7.85e-09, -9.67e-10, 7.2e-12),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (21.61, 2.42, 1.68893),  # 1
        (64.41, 2.12, None),
        (-20.22, 3.24, 1.834),
        (16.94, 3.67, 1.51633),
        (-32.52, 0.5, None),  # 5
        (75.69, 3.45, 1.58913),
        (-28.24, 0.15, None),
        (-325.6, 2.99, 1.58913),
        (-24.72, d9, None),
        (-33.626, 2.89, 1.68893),  # 10
        (-20.366, 4.3, None),
        (-16.777, 1.3, 1.713),
        (-46.911, 2.35, None),
        (-19.405, 1.3, 1.62299),
        (-120.508, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5113287A/example-2")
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
