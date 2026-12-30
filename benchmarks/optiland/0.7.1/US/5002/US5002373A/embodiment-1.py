"""Zoom lens, 11 elements, 39.4 to 101 mm, f/4.62 to 6.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d19, d23
    1: (3.616, 18.091, 10.022609),
    2: (11.47, 9.229, 28.970447),
    3: (16.524, 2.637, 58.430183),
}


def rows(d6, d19, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (349.7273, 1.5, 1.83687),  # 1
        (32.5385, 1.1, None),
        (43.184, 3.48, 1.61827),
        (357.2278, 0.2, None),
        (27.9438, 5.2, 1.51737),  # 5
        (-95.941, d6, None),
        (-33.4809, 1.3, 1.7745),
        (21.53, 0.8, None),
        (26.1781, 2.51, 1.80918),
        (-858.4002, 8.2359, None),  # 10
        (INF, 3.5, None),
        (-138.7143, 2.8, 1.62222),
        (-29.6192, 0.1, None),
        (26.6609, 4.0, 1.59047),
        (-27.7217, 1.15, None),  # 15
        (-20.0698, 1.62, 1.74332),
        (28.4569, 2.37, None),
        (49.8487, 3.285, 1.56989),
        (-19.9741, d19, None),
        (-32.3382, 3.297, 1.78859),  # 20
        (-18.0269, 1.5068, None),
        (-17.1137, 1.6, 1.7745),
        (125.4252, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5002373A/embodiment-1")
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
