"""Zoom lens, 12 elements, 82.5 to 55 mm, f/3.01 to 2.5. Optiland 0.7.1.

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

POSITIONS = {  # d6, d12, d26
    1: (1.5, 20.664, 16.133943),
    2: (18.911, 8.469, 16.134273),
    3: (33.836, 1.5, 16.134323),
}


def rows(d6, d12, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (1155.375, 3.0, 1.62041),  # 1
        (45.295, 10.0, None),
        (-489.891, 2.7, 1.62041),
        (148.763, 0.1, None),
        (77.002, 5.0, 1.7552),  # 5
        (509.009, d6, None),
        (59.81, 5.0, 1.618),
        (-16136.841, 0.1, None),
        (76.557, 2.2, 1.84666),
        (40.218, 2.0, None),  # 10
        (48.575, 5.8, 1.618),
        (-171.636, d12, None),
        (36.489, 6.0, 1.7552),
        (153.417, 3.0, None),
        (243.127, 2.2, 1.74),  # 15
        (30.516, 11.5, None),
        (-90.478, 2.2, 1.84666),
        (77.337, 18.0, None),
        (-289.606, 7.3, 1.62041),
        (-57.779, 0.1, None),  # 20
        (243.162, 5.7, 1.62041),
        (-183.238, 0.1, None),
        (71.282, 7.5, 1.62041),
        (361.925, 5.0, None),
        (INF, 40.0, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5914820A/embodiment-19")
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
