"""Wide-angle zoom lens, 8 elements, 100 to 189 mm, f/4 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d16
    1: (65.6161, 4.1469, 109.8871),
    2: (20.5836, 32.9514, 109.8943),
    3: (2.0744, 55.3056, 109.8963),
}


def rows(d6, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (82.65, 4.31, 1.6968),  # 1
        (45.31, 21.19, None),
        (-315.25, 3.75, 1.6968),
        (262.54, 0.71, None),
        (66.92, 7.1, 1.7552),  # 5
        (103.67, d6, None),
        (83.95, 8.49, 1.6968),
        (-326.95, 5.56, None),
        (46.73, 10.61, 1.60729),
        (144.02, 2.57, None),  # 10
        (-493.88, 8.93, 1.84666),
        (43.65, 11.16, None),
        (195.02, 8.1, 1.68893),
        (-95.78, d14, None),
        (121.54, 4.17, 1.48749),  # 15
        (88.2, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4647160A/example-2")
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
