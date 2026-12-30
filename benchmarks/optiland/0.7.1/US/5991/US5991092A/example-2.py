"""Zoom lens, 29 elements, 12.28 to 212.38 mm, f/2.25 to 2.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 37
EPD = 0.61  # no value depends on it

POSITIONS = {  # d16, d23, d30, d34, d57
    1: (5.19, 160.25, 4.5, 4.34, 18.03626),
    2: (110.48, 27.47, 3.94, 32.39, 18.03273),
    3: (120.68, 4.16, 4.5, 44.93, 18.04135),
}


def rows(d16, d23, d30, d34, d57):
    """Surfaces 1 to 57: radius, thickness, index."""
    return [
        (350.81, 4.3, 1.7725),  # 1
        (110.28, 43.0, None),
        (-371.42, 3.8, 1.7725),
        (1520.4, 1.0, None),
        (203.02, 12.8, 1.84665),  # 5
        (547.51, 3.5, None),
        (131.92, 23.0, 1.43875),
        (-2447.0, 0.2, None),
        (242.88, 3.7, 1.80517),
        (115.64, 10.0, None),  # 10
        (204.65, 16.0, 1.497),
        (-450.67, 0.2, None),
        (207.68, 11.8, 1.497),
        (-5428.9, 0.2, None),
        (180.0, 10.0, 1.618),  # 15
        (662.36, d16, None),
        (64.401, 3.0, 1.741),
        (48.56, 11.0, None),
        (-148.2, 2.0, 1.80609),
        (54.067, 8.7, None),  # 20
        (-66.091, 2.0, 1.72916),
        (54.06, 8.3, 1.84665),
        (-287.63, d23, None),
        (-196.19, 5.0, 1.497),
        (-87.133, 0.2, None),  # 25
        (431.0, 2.4, 1.84665),
        (83.964, 11.5, 1.497),
        (-106.38, 0.2, None),
        (88.03, 8.0, 1.497),
        (-264.76, d30, None),  # 30
        (1540.1, 6.0, 1.497),
        (-152.19, 0.2, None),
        (116.55, 6.0, 1.497),
        (552.65, d34, None),
        (-81.762, 2.0, 1.7725),  # 35
        (124.718, 5.0, None),
        (INF, 6.5, None),
        (-51.961, 2.0, 1.7725),
        (45.41, 7.4, 1.84665),
        (-35.934, 2.3, None),  # 40
        (-30.434, 2.0, 1.804),
        (-72.498, 13.7, None),
        (-35.865, 5.0, 1.73399),
        (-37.915, 5.0, None),
        (-277.51, 8.0, 1.5168),  # 45
        (-45.165, 0.2, None),
        (122.208, 5.0, 1.5168),
        (-310.741, 2.0, 1.8348),
        (37.176, 5.0, None),
        (79.378, 12.3, 1.5168),  # 50
        (-22.573, 2.0, 1.80517),
        (-55.008, 0.2, None),
        (213.274, 9.7, 1.5168),
        (-38.267, 0.0, None),
        (INF, 50.0, 1.6968),  # 55
        (INF, 19.0, 1.51633),
        (INF, d57, None),  # 57
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5991092A/example-2")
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
