"""Camera lens, 11 elements, 50.644 mm. Optiland 0.7.1.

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

ROWS = [  # radius, thickness, index
    (45.903, 5.79, 1.83481),  # 1
    (27.505, 5.59, None),
    (77.934, 5.81, 1.84666),
    (26.73, 9.68, None),
    (95.73, 9.99, 1.883),  # 5
    (-47.642, 9.99, 1.48749),
    (33.802, 10.0, 1.816),
    (70.562, 2.23, None),
    (-48.198, 4.04, 1.62041),
    (-28.896, 9.86, None),  # 10
    (INF, 8.0, None),
    (33.642, 5.0, 1.84666),
    (46.383, 6.66, None),
    (-261.75, 1.29, 1.7552),
    (27.778, 12.63, 1.497),  # 15
    (-19.183, 1.59, 1.7),
    (-43.227, 0.2, None),
    (-118.58, 3.49, 1.83481),
    (-50.249, 61.402734, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8593740B2/example-2")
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
