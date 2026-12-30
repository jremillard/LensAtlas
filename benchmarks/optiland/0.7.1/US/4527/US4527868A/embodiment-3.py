"""Telephoto lens, 9 elements, 100 mm, f/2. Optiland 0.7.1.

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
    (68.0208, 8.0005, 1.497),  # 1
    (-266.8289, 0.2021, None),
    (42.3597, 6.4007, 1.497),
    (145.2983, 2.2019, None),
    (281.4384, 3.2018, 1.63636),  # 5
    (46.8152, 14.0014, None),
    (26.0506, 4.8014, 1.72),
    (42.5384, 2.8022, None),
    (21.7106, 2.0, 1.51454),
    (14.8613, 6.4, None),  # 10
    (-76.2281, 1.6014, 1.6134),
    (23.0764, 3.2, 1.618),
    (41.1764, 12.4018, None),
    (69.72, 1.6006, 1.70154),
    (40.7171, 3.2, 1.697),  # 15
    (-70.5357, 35.799948, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4527868A/embodiment-3")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
