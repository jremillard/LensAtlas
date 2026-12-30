"""Zoom lens, 5 elements, 23.9 to 48.4 mm, f/5.9 to 9.2. Optiland 0.7.1.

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

POSITIONS = {  # d6, d10
    1: (7.61, 7.838929),
    2: (3.7, 29.975463),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-8.525426, -0.0006822857, -3.84737e-06, -4.289756e-07, 5.508285e-10),
    4: (-0.2812211, 4.509014e-06, 7.016549e-06, 7.834742e-08, -2.461998e-10),
    7: (-24.61019, -0.000222226, 3.644828e-05, -1.2515e-06, 2.30473e-08),
    8: (-10.376626, -0.0009912453, 3.500264e-05, -1.037293e-06, 9.313598e-09),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (-13.555, 0.9, 1.84665),  # 1
        (-25.721, 1.49, None),
        (120.0, 1.2, 1.49023),
        (1000.0, 1.04, None),
        (26.099, 3.4, 1.48749),  # 5
        (-7.445, d6, None),
        (-20.416, 2.23, 1.49023),
        (-11.676, 2.1, None),
        (-5.944, 1.0, 1.72916),
        (-31.455, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5991095A/embodiment-2")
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
