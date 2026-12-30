"""Zoom lens, 22 elements, 9.5 to 185.25 mm, f/1.85 to 2.85. Optiland 0.7.1.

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

POSITIONS = {  # d7, d15, d18, d39
    1: (0.65, 53.75, 5.1, 10.00665),
    2: (35.6, 13.79, 10.11, 10.00856),
    3: (52.03, 6.32, 1.15, 10.04654),
}


def rows(d7, d15, d18, d39):
    """Surfaces 1 to 39: radius, thickness, index."""
    return [
        (600.261, 2.2, 1.76168),  # 1
        (81.461, 11.42, 1.49845),
        (-290.956, 7.63, None),
        (86.701, 7.86, 1.62267),
        (3044.71, 0.15, None),  # 5
        (66.016, 6.01, 1.73234),
        (145.708, d7, None),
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
        (INF, 1.8, None),
        (-231.233, 3.33, 1.6734),  # 20
        (-49.133, 0.2, None),
        (-170.365, 4.05, 1.51976),
        (-38.625, 0.2, None),
        (36.315, 10.16, 1.48915),
        (-35.564, 1.66, 1.83932),  # 25
        (INF, 36.0, None),
        (97.385, 6.35, 1.50349),
        (-44.438, 0.2, None),
        (-535.654, 1.4, 1.83932),
        (21.016, 7.22, 1.50349),  # 30
        (-424.093, 1.5, None),
        (38.505, 8.29, 1.52033),
        (-27.482, 1.4, 1.77621),
        (91.36, 0.3, None),
        (38.429, 6.84, 1.5343),  # 35
        (-52.407, 5.0, None),
        (INF, 30.0, 1.60718),
        (INF, 16.2, 1.51825),
        (INF, d39, None),  # 39
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6965481B2/embodiment-1")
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
