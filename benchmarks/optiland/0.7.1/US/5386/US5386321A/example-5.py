"""Zoom lens, 5 elements, 39.1 to 68 mm, f/4.6 to 8. Optiland 0.7.1.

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

POSITIONS = {  # d6, d10
    1: (13.2916, 8.733621),
    2: (7.5513, 21.761859),
    3: (3.1994, 38.930627),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (6.2967, 7.6367e-05, 2.0592e-07, 2.7824e-09, 4.8829e-11),
    7: (0.0, 9.3729e-06, 1.2606e-07, -3.0141e-09, 0.0),
    8: (0.0044, -4.3684e-05, 6.4361e-07, -1.5684e-08, 6.1362e-11),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (83.5479, 2.0, 1.49216),  # 1
        (50.8906, 6.643, None),
        (60.5568, 1.6, 1.5927),
        (16.6254, 5.783, 1.49782),
        (-15.1887, 0.936, None),  # 5
        (INF, d6, None),
        (-36.3535, 4.236, 1.49216),
        (-22.5844, 5.557, None),
        (-11.0049, 1.886, 1.48749),
        (-193.7938, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5386321A/example-5")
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
