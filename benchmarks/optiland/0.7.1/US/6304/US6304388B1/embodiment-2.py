"""Zoom lens for a film scanner or printer, 17 elements, magnification 0.86 to 0.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it
DISTANCE = 31.04  # of the object

POSITIONS = {  # d14, d18, d28, d36, d41
    1: (2.0, 1.2, 48.268, 4.874, 10.00252),
    2: (6.083, 32.615, 15.13, 2.514, 10.00109),
    3: (2.0, 52.221, 0.1, 2.021, 10.00047),
}


def rows(d14, d18, d28, d36, d41):
    """Surfaces 1 to 41: radius, thickness, index."""
    return [
        (INF, 2.5, 1.5231),  # 1
        (INF, 46.78, None),
        (-49.574, 4.0, 1.61659),
        (853.898, 10.0, None),
        (-657.67, 8.0, 1.618),  # 5
        (-83.759, 1.0, None),
        (186.0, 8.0, 1.618),
        (-186.0, 0.6, None),
        (70.475, 7.0, 1.618),
        (310.03, 2.6, None),  # 10
        (36.463, 8.0, 1.691),
        (77.721, 4.0, 1.66446),
        (26.289, 45.0, None),
        (INF, d14, None),
        (-266.013, 1.0, 1.67339),  # 15
        (38.14, 1.19, None),
        (41.241, 1.4, 1.8335),
        (125.271, d18, None),
        (-294.514, 5.36, 1.7545),
        (-52.468, 0.1, None),  # 20
        (-57.881, 2.0, 1.67339),
        (-287.308, 0.1, None),
        (207.293, 10.96, 1.4931),
        (-35.374, 0.1, None),
        (-35.341, 1.0, 1.74),  # 25
        (105.541, 0.1, None),
        (101.649, 9.38, 1.75),
        (-68.984, d28, None),
        (41.095, 13.32, 1.7425),
        (61.318, 28.03, None),  # 30
        (-122.336, 2.0, 1.70055),
        (34.795, 3.72, None),
        (92.393, 6.17, 1.4931),
        (-61.576, 0.1, None),
        (40.753, 9.99, 1.85),  # 35
        (94.229, d36, None),
        (INF, 20.0, 1.744),
        (INF, 2.4, 1.5231),
        (INF, 0.5, None),
        (INF, 0.8, 1.5168),  # 40
        (INF, d41, None),  # 41
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6304388B1/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["magnification_1"] = magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["magnification_2"] = magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
