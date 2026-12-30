"""Telephoto lens with image stabilizer, 12 elements, 157 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d15, d25
    1: (20.632, 38.9928),
    2: (0.231, 59.395),
}


def rows(d15, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (73.986, 7.405, 1.4931),  # 1
        (815.574, 0.235, None),
        (42.864, 8.093, 1.4931),
        (92.729, 0.267, None),
        (41.557, 6.159, 1.72),  # 5
        (69.854, 1.538, None),
        (87.788, 4.338, 1.721),
        (26.347, 20.823, None),
        (INF, 1.4, None),
        (215.13, 3.237, 1.7552),  # 10
        (-44.57, 2.428, 1.7106),
        (80.943, 5.568, None),
        (-158.608, 2.428, 1.58144),
        (60.171, 9.088, None),
        (INF, d15, None),  # 15
        (131.255, 5.129, 1.48749),
        (-48.379, 0.1, None),
        (61.338, 3.278, 1.8205),
        (233.721, 2.011, None),
        (-67.693, 1.9, 1.8205),  # 20
        (-3489.184, 20.821, None),
        (-1757.006, 1.9, 1.71736),
        (87.925, 13.671, None),
        (984.204, 5.591, 1.6968),
        (-51.759, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6512633B2/embodiment-16")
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
print(json.dumps(out))
