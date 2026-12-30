"""Zoom lens, 24 elements, 9.5 to 185.25 mm, f/2 to 2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 0.48  # no value depends on it

POSITIONS = {  # d7, d15, d18, d43
    1: (1.08, 53.75, 5.1, 8.831922),
    2: (36.03, 13.79, 10.11, 8.831182),
    3: (52.46, 6.32, 1.15, 8.804903),
}


def rows(d7, d15, d18, d43):
    """Surfaces 1 to 43: radius, thickness, index."""
    return [
        (622.723, 2.2, 1.76168),  # 1
        (77.855, 12.34, 1.48915),
        (-323.998, 7.78, None),
        (86.923, 8.56, 1.62032),
        (-1529.464, 0.15, None),  # 5
        (64.688, 6.06, 1.73234),
        (134.784, d7, None),
        (111.445, 0.8, 1.88814),
        (16.812, 4.65, None),
        (-47.842, 0.7, 1.82017),  # 10
        (33.779, 2.24, None),
        (28.944, 5.2, 1.81264),
        (-29.192, 0.54, None),
        (-24.664, 0.7, 1.79196),
        (132.572, d15, None),  # 15
        (-28.806, 0.75, 1.74679),
        (37.218, 3.81, 1.85501),
        (449.023, d18, None),
        (INF, 1.4, None),
        (-167.968, 4.19, 1.66152),  # 20
        (-28.839, 0.2, None),
        (216.499, 2.57, 1.48915),
        (-159.531, 0.0, None),
        (88.816, 6.34, 1.48915),
        (-29.606, 1.2, 1.83932),  # 25
        (-76.274, 30.0, None),
        (59.688, 1.2, 1.48915),
        (35.023, 2.5, None),
        (43.898, 4.98, 1.69979),
        (-79.43, 2.5, None),  # 30
        (-45.969, 1.2, 1.88815),
        (72.323, 7.79, 1.48915),
        (-28.72, 0.15, None),
        (129.989, 1.2, 1.80642),
        (29.797, 3.71, None),  # 35
        (66.757, 9.33, 1.51976),
        (-17.449, 1.2, 1.88815),
        (-49.582, 3.79, None),
        (819.738, 4.62, 1.66152),
        (-31.246, 4.0, None),  # 40
        (INF, 30.0, 1.60718),
        (INF, 16.2, 1.51825),
        (INF, d43, None),  # 43
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6965481B2/embodiment-4")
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
