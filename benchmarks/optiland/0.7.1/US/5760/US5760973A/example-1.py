"""Camera lens, 7 elements, 28.1 mm, f/2.86. Optiland 0.7.1.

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

POSITIONS = {  # d12
    1: (17.21803,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.0665, -2.72e-05, -1.415e-06, 4.466e-08, -6.139e-10),
    11: (0.5327, -8.3178e-05, 2.884e-06, -1.0011e-07, 1.0731e-09),
}  # fmt: skip


def rows(d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-24.427, 1.0, 1.64769),  # 1
        (48.935, 0.08, None),
        (12.031, 3.43, 1.757),
        (-14.84, 0.9, 1.68893),
        (-36.502, 0.8, None),  # 5
        (INF, 2.41, None),
        (-10.144, 0.8, 1.48749),
        (34.733, 4.37, 1.835),
        (-8.514, 0.8, 1.74077),
        (-19.156, 2.45, None),  # 10
        (-9.27, 1.2, 1.60342),
        (-16.394, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5760973A/example-1")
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
print(json.dumps(out))
