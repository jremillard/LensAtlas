"""Zoom lens, 6 elements, 28.95 to 78 mm, f/3.62 to 9.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (11.59, 7.558781),
    2: (3.65, 36.449132),
    3: (1.43, 58.23932),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-4550.0, 0.0002023, 1.695e-07, 3.029e-08, -3.671e-11),
    9: (50.91, 6.747e-05, 4.808e-07, -1.369e-09, 1.273e-10),
    10: (0.0, -1.104e-05, 2.762e-07, -1.019e-08, 1.538e-10),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-26.0, 1.5, 1.72874),  # 1
        (251.52, 0.37, None),
        (173.85, 4.8, 1.575),
        (-8.8, 1.84, 1.84665),
        (-14.27, 1.62, None),  # 5
        (-71.33, 2.78, 1.48749),
        (-12.13, 0.5, None),
        (INF, d8, None),
        (-67.96, 3.13, 1.72874),
        (-32.96, 4.61, None),  # 10
        (-10.41, 1.5, 1.77249),
        (-55.09, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6008953A/example-2")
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
