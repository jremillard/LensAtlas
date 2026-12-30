"""Zoom lens, 7 elements, 29 to 89.1 mm, f/5.8 to 11.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (12.7755, 6.892019),
    2: (5.54481, 29.27039),
    3: (1.23674, 70.277606),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.00017665, -1.3885e-06, -6.1087e-09),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-24.421, 2.98, 1.8044),  # 1
        (51.1635, 0.4496, None),
        (29.2635, 2.3, 1.52542),
        (35.0592, 0.6098, None),
        (355.3994, 2.7887, 1.51633),  # 5
        (-22.3932, 1.3343, None),
        (49.3034, 5.1349, 1.51633),
        (-13.1547, 1.0, None),
        (INF, d9, None),
        (-259.5757, 4.0024, 1.48749),  # 10
        (-15.4972, 0.3, None),
        (-22.3595, 1.1, 1.6968),
        (-124.0111, 3.9989, None),
        (-12.153, 1.8, 1.6968),
        (-88.8217, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6510009B2/embodiment-5")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
