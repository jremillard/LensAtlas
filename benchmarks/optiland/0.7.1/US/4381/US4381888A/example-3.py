"""Wide-angle lens, 13 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.9994, 0.274, 1.618),  # 1
    (3.6523, 0.0057, None),
    (1.3438, 0.0742, 1.8061),
    (0.6159, 0.3006, None),
    (1.6039, 0.057, 1.804),  # 5
    (0.6185, 0.2083, None),
    (6.5542, 0.137, 1.58913),
    (-2.3202, 0.057, None),
    (5.1019, 0.057, 1.804),
    (0.7289, 0.0808, None),  # 10
    (1.1996, 0.1712, 1.80518),
    (-1.7084, 0.3835, 1.48749),
    (-0.7172, 0.0855, None),
    (-5.0194, 0.4167, 1.58913),
    (-0.659, 0.057, 1.7552),  # 15
    (24.433, 0.0399, None),
    (-3.4649, 0.1484, 1.51633),
    (-0.9369, 0.0057, None),
    (-2.4527, 0.057, 1.883),
    (1.3232, 0.4224, 1.48749),  # 20
    (-1.117, 0.0057, None),
    (-67.2607, 0.1884, 1.804),
    (-2.1609, 2.103788, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4381888A/example-3")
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
