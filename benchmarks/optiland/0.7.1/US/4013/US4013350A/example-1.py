"""Wide-angle lens, 10 elements, 100 mm, f/2. Optiland 0.7.1.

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
    (339.72, 49.41, 1.64),  # 1
    (952.881, 0.49, None),
    (218.581, 9.95, 1.7432),
    (93.059, 32.61, None),
    (162.58, 8.74, 1.51821),  # 5
    (76.282, 24.31, None),
    (213.538, 8.74, 1.7432),
    (97.733, 13.345, None),
    (INF, 7.28, 1.5168),
    (INF, 13.345, None),  # 10
    (202.478, 81.34, 1.7847),
    (-272.635, 28.77, None),
    (857.551, 33.97, 1.64),
    (-126.036, 4.85, 1.84666),
    (276.629, 14.56, None),  # 15
    (-766.797, 17.62, 1.51821),
    (-124.736, 0.49, None),
    (5992.735, 17.96, 1.7432),
    (-233.291, 1.7432, None),
    (5117.276, 13.54, 1.6968),  # 20
    (-384.364, 193.146, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4013350A/example-1")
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
