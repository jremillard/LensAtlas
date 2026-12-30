"""Telephoto lens with image stabilizer, 11 elements, 235 mm, f/2.88. Optiland 0.7.1.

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

POSITIONS = {  # d11, d17, d23
    1: (2.096, 20.5, 58.0009),
    2: (13.016, 9.579, 58.004),
}


def rows(d11, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (77.674, 15.0, 1.4931),  # 1
        (-463.495, 0.5, None),
        (108.096, 8.0, 1.4931),
        (372.438, 0.5, None),
        (71.928, 8.0, 1.72),  # 5
        (156.279, 5.0, None),
        (-641.461, 4.0, 1.721),
        (51.736, 21.617, None),
        (267.87, 5.0, 1.71736),
        (-502.119, 3.0, None),  # 10
        (INF, d11, None),
        (293.068, 6.0, 1.7552),
        (-59.485, 2.5, 1.70154),
        (66.17, 8.5, None),
        (-81.921, 3.5, 1.64769),  # 15
        (-735.375, 4.0, None),
        (INF, d17, None),
        (-173.588, 8.0, 1.48749),
        (-60.294, 25.0, None),
        (-46.053, 4.0, 1.72342),  # 20
        (-65.968, 0.1, None),
        (260.639, 6.0, 1.72),
        (-165.087, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6512633B2/embodiment-13")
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
