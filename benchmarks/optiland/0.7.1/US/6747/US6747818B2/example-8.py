"""Document scanner lens of 4 elements, 63.63 mm, f/5.01, example 8. Optiland 0.7.1.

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
DISTANCE = 1e-06  # of the object

POSITIONS = {  # d10
    1: (4.694238,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -3.66708e-06, -1.16532e-08, 2.1479e-10, -1.33775e-12),
    9: (0.0, -1.46868e-05, 4.32801e-08, -5.3563e-11, 2.59883e-14),
    10: (0.0, -1.60498e-05, 3.0802e-08, -2.84394e-11, 1.00585e-14),
}  # fmt: skip


def rows(d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (INF, 3.2, 1.5168),  # 1
        (INF, 455.57, None),
        (35.539, 4.88, 1.48749),
        (212.293, 9.32, None),
        (-51.136, 8.0, 1.72825),  # 5
        (516.722, 2.35, None),
        (310.769, 8.0, 1.6935),
        (-42.331, 67.1, None),
        (-51.91, 2.0, 1.53046),
        (106.745, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6747818B2/example-8")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["m"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
