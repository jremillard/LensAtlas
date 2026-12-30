"""Wide zoom projector lens 20.49 to 34.84 mm, F/2.07 to F/2.7, example 1. Optiland 0.7.1.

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
DISTANCE = 2000.0  # of the object

POSITIONS = {  # d10, d20
    1: (21.9, 38.7),
    2: (11.13, 46.1),
    3: (2.1, 56.67),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (376.158, 6.73786e-05, -1.52616e-07, 5.16285e-10, -5.35296e-13),
    4: (51.0936, 5.8401e-05, -1.96316e-07, 6.75631e-10, -1.27628e-12),
    11: (0.225323, -6.36685e-06, -3.36434e-09, 1.37668e-11, -3.38975e-14),
    12: (-3.64182, 9.74482e-06, -2.81257e-09, 0.0, 0.0),
    20: (-17.1317, -3.63413e-05, 1.84683e-07, -5.78782e-10, 9.36511e-13),
}  # fmt: skip


def rows(d10, d20):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (41.806, 1.7, 1.8042),  # 1
        (19.421, 4.6, None),
        (339.559, 3.22, 1.50914),
        (146.858, 11.82, None),
        (-37.83, 1.59, 1.497),  # 5
        (176.091, 0.53, None),
        (55.888, 6.0, 1.80518),
        (-638.362, 6.1, None),
        (-22.304, 1.2, 1.6968),
        (-30.294, d10, None),  # 10
        (26.674, 6.7, 1.6691),
        (-58.835, 0.88, None),
        (52.722, 2.4, 1.6968),
        (64.463, 1.15, 1.7552),
        (27.18, 8.11, None),  # 15
        (-34.072, 1.07, 1.8061),
        (76.559, 5.92, 1.48749),
        (-25.425, 0.1, None),
        (138.095, 4.56, 1.5176),
        (-36.649, d20, None),  # 20
        (INF, 3.0, 1.5168),
        (INF, 0.42, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6888682B2/example-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["image_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["image_3"] = focus(lens)
print(json.dumps(out))
