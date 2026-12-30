"""Document scanner lens, 61.62 mm, f/4.80, example 5. Optiland 0.7.1.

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

POSITIONS = {  # d12
    1: (1.040924,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 3.13841e-07, -7.22203e-10, -4.79523e-11, 1.38768e-13),
    11: (0.0, 9.80652e-06, -1.78814e-08, 2.17574e-11, -9.08966e-15),
}  # fmt: skip


def rows(d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (INF, 3.2, 1.5168),  # 1
        (INF, 438.65, None),
        (35.901, 8.0, 1.7433),
        (76.694, 2.43, None),
        (-64.307, 8.0, 1.68893),  # 5
        (34.79, 0.58, None),
        (54.494, 8.0, 1.834),
        (-319.753, 0.1, None),
        (109.219, 8.0, 1.48749),
        (-45.001, 70.04, None),  # 10
        (-38.671, 2.58, 1.53046),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6747818B2/example-5")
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
