"""Telephoto lens, 8 elements, 100 mm, f/4.5. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (43.072, 4.61, 1.497),  # 1
    (-51.503, 2.3, None),
    (-45.9, 0.74, 1.7859),
    (-415.271, 0.26, None),
    (22.772, 3.44, 1.43425),  # 5
    (97.851, 12.08, None),
    (30.633, 0.9, 1.6935),
    (10.344, 3.85, 1.48749),
    (121.197, 7.53, None),
    (296.177, 1.28, 1.80518),  # 10
    (-28.276, 0.77, 1.66672),
    (14.937, 16.27, None),
    (15.898, 1.28, 1.58267),
    (21.369, 21.596585, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4904070A/example-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
