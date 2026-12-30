"""Zoom lens, 9 elements, 6.3 to 23.3 mm, f/2.4 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.31  # no value depends on it

POSITIONS = {  # d6, d10, d17, d19, d21
    1: (0.521, 11.962, 7.311, 0.2, 0.596617),
    2: (4.808, 3.713, 6.29, 5.183, 0.524649),
    3: (1.762, 0.255, 5.677, 12.3, 0.326708),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, 0.00015464, 2.3539e-05, 1.4487e-06, -5.7241e-08),
    14: (0.0, -0.0014805, -5.0395e-06, 1.7754e-06, -1.2369e-08),
    15: (0.0, 0.00041729, -4.3939e-05, 2.5998e-06, -2.8596e-08),
}  # fmt: skip


def rows(d6, d10, d17, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (18.611, 0.85, 1.9229),  # 1
        (10.025, 2.221, None),
        (INF, 10.2, 1.804),
        (INF, 0.49, None),
        (-38.404, 1.18, 1.699),  # 5
        (-14.412, d6, None),
        (-12.722, 0.4, 1.744),
        (14.684, 0.2, None),
        (13.385, 1.234, 1.9229),
        (85.033, d10, None),  # 10
        (6.786, 3.405, 1.4875),
        (-6.2, 0.35, 1.834),
        (-54.737, 0.285, None),
        (7.224, 2.307, 1.4875),
        (-6.588, 0.05, None),  # 15
        (7.601, 0.8, 1.834),
        (4.467, d17, None),
        (-5.991, 0.5, 1.834),
        (-19.654, d19, None),
        (INF, 0.6, 1.5163),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7248418B2/example-14")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
