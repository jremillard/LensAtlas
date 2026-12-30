"""Zoom lens, 9 elements, 23.83 to 87.05 mm, f/5.7 to 9.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d15, d19
    1: (3.0, 6.61, 5.160678),
    2: (10.1, 1.6, 51.425937),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0310814, -7.439525e-05, -7.309457e-07, -1.066711e-08, -8.273085e-11),
    15: (-1.0216163, 0.0001339037, 5.987307e-07, 8.316756e-09, 8.501584e-11),
    16: (-2.7491174, 0.0001024361, 1.383846e-06, 1.076929e-08, 1.913501e-10),
    17: (0.35774, 1.406197e-05, -8.046605e-07, 2.367099e-09, 2.4098e-10),
}  # fmt: skip


def rows(d6, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (28.717, 1.0, 1.834),  # 1
        (246.598, 0.63, None),
        (-34.25, 2.5, 1.834),
        (19.452, 0.1, None),
        (10.588, 1.89, 1.49),  # 5
        (167.307, d6, None),
        (INF, 1.91, None),
        (-7.153, 1.0, 1.73516),
        (-10.548, 0.1, None),
        (12.048, 2.38, 1.49),  # 10
        (-21.995, 0.1, None),
        (120.864, 1.0, 1.834),
        (15.714, 0.18, None),
        (20.456, 2.17, 1.63071),
        (-13.215, d15, None),  # 15
        (-10.978, 2.0, 1.49588),
        (-13.22, 2.66, None),
        (-8.278, 1.3, 1.65095),
        (-2975.852, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6043939A/table-9")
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
