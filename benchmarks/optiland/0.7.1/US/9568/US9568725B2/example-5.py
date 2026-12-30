"""Endoscope objective, 6 elements, 0.967 mm, f/2.987. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.048  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 0.5828, 1.88815),  # 1
    (1.38, 1.2587, None),
    (-3.9557, 1.8182, 1.85504),
    (-3.6853, 0.4429, None),
    (INF, 0.9324, 1.49357),  # 5
    (INF, 0.4196, None),
    (INF, 0.0699, None),
    (INF, 0.2331, None),
    (8.3963, 1.7716, 1.83932),
    (-5.4522, 0.2564, None),  # 10
    (5.2308, 1.8182, 1.73234),
    (-1.958, 0.7459, 1.93429),
    (-22.1492, 0.8858, None),
    (3.4615, 1.1655, 1.51825),
    (INF, 0.0233, 1.515),  # 15
    (INF, 0.8159, 1.507),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9568725B2/example-5")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
