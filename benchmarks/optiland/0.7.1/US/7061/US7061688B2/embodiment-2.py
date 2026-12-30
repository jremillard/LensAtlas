"""Zoom lens, 7 elements, 6.41 to 17.93 mm, f/3.6 to 5.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.32  # no value depends on it

POSITIONS = {  # d6, d15, d17
    1: (22.62, 14.09, 0.001182),
    2: (3.2, 28.06, -0.002572),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-7.43837, -0.000208844, 1.00524e-05, -1.54069e-07, 1.09167e-09),
    4: (-2.62021, 0.00029275, 2.10973e-06, -3.31974e-08, -5.75841e-10),
    12: (-1.79753, 0.000380714, 1.63194e-05, -8.20778e-08, -2.33197e-09),
    13: (-2.14113, 0.000599438, 1.52532e-05, 7.96453e-07, 1.40396e-09),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (14.916, 1.0, 1.8348),  # 1
        (7.69, 2.85, None),
        (9.91, 1.2, 1.8061),
        (5.12, 3.35, None),
        (11.853, 2.41, 1.92285),  # 5
        (20.858, d6, None),
        (INF, 0.6, None),
        (7.533, 2.55, 1.62299),
        (-59.09, 2.19, None),
        (-12.361, 1.0, 1.85),  # 10
        (10.004, 0.2, None),
        (7.55, 3.75, 1.5225),
        (-22.592, 0.3, None),
        (33.309, 2.18, 1.51823),
        (-29.43, d15, None),  # 15
        (INF, 1.1, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7061688B2/embodiment-2")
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
