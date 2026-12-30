"""Wide zoom projector lens 20.5 to 34.85 mm, F/2.07 to F/2.78, example 5. Optiland 0.7.1.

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

POSITIONS = {  # d9, d19
    1: (19.42, 38.0),
    2: (9.15, 47.01),
    3: (2.1, 57.52),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-290.056, 5.75052e-05, -1.12235e-07, 4.18545e-10, -5.13328e-13),
    4: (686.271, 3.65126e-05, -9.17797e-08, 3.58076e-10, -1.05402e-12),
    8: (-0.312349, -7.26388e-06, -2.76078e-08, -1.28642e-11, -5.43465e-13),
    10: (0.973726, -5.38604e-06, -1.42938e-08, 2.52059e-12, -1.27605e-13),
    11: (-2.49011, 9.94834e-06, -3.61827e-09, -2.99959e-11, 9.64089e-14),
    19: (-17.3255, -3.38162e-05, 2.37688e-07, -8.11852e-10, 1.82309e-12),
}  # fmt: skip


def rows(d9, d19):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (53.961, 1.55, 1.80518),  # 1
        (20.813, 4.23, None),
        (136.815, 6.91, 1.583),
        (446.191, 13.38, None),
        (-26.652, 2.24, 1.497),  # 5
        (30.659, 6.46, 1.80518),
        (-527.77, 5.35, None),
        (-16.675, 2.26, 1.50914),
        (-21.684, d9, None),
        (27.149, 6.2, 1.70154),  # 10
        (-102.364, 2.44, None),
        (57.409, 4.06, 1.60311),
        (-67.042, 1.0, 1.64769),
        (43.478, 3.77, None),
        (-44.87, 2.0, 1.76182),  # 15
        (30.491, 6.22, 1.5168),
        (-40.047, 0.1, None),
        (248.74, 3.8, 1.5168),
        (-35.989, d19, None),
        (-100.0, 3.5, 1.834),  # 20
        (-41.926, 0.7, None),
        (INF, 3.0, 1.5168),
        (INF, 0.432, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6888682B2/example-5")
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
