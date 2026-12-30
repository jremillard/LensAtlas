"""Zoom lens, 9 elements, 9.2697 to 26.182 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d10, d25
    1: (0.6, 0.517, 16.556, 0.2498963),
    2: (9.286, 1.378, 7.009, 0.2497085),
    3: (16.341, 0.5, 0.832, 0.2498207),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -5.1e-05, -1.5072e-07, 1.2371e-09, 1.991e-10),
    18: (0.0, 4.9152e-06, 3.353e-08, 2.3344e-09, -2.8938e-11),
}  # fmt: skip


def rows(d4, d8, d10, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (24.524, 2.0, 1.84666),  # 1
        (19.08, 0.6, None),
        (20.4803, 6.3, 1.6968),
        (195.5354, d4, None),
        (38.0267, 0.9, 1.6968),  # 5
        (9.7446, 3.8, None),
        (-21.0838, 1.0, 1.6968),
        (31.2438, d8, None),
        (22.4284, 2.3, 1.84666),
        (-844.1494, d10, None),  # 10
        (INF, 1.9626, None),
        (23.9559, 7.3226, 1.834),
        (-28.1229, 1.1, None),
        (-11.9093, 2.1541, 1.84666),
        (30.7128, 0.85, None),  # 15
        (-449.3856, 5.4, 1.6968),
        (-12.9747, 0.15, None),
        (34.1383, 4.2, 1.6968),
        (-25.0257, 1.0, None),
        (INF, 12.0, 1.51633),  # 20
        (INF, 0.3, None),
        (INF, 6.0, 1.54771),
        (INF, 2.5, None),
        (INF, 1.0, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4906079A/embodiment-6")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
