"""Endoscope objective with focusing, 8 elements, 1.62 mm, f/6.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 12
EPD = 0.076  # no value depends on it

POSITIONS = {  # d9, d12
    1: (0.18, 0.32),
    2: (0.35, 0.15),
}


def rows(d9, d12):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (INF, 0.42, 1.88814),  # 1
        (1.475, 0.65, None),
        (INF, 0.3, 1.52498),
        (INF, 0.05, None),
        (3.85, 0.64, 1.73234),  # 5
        (-3.7, 0.25, None),
        (-3.067, 0.34, 1.77621),
        (4.121, 0.33, 1.85504),
        (5.78, d9, None),
        (1.998, 0.55, 1.77621),  # 10
        (7.369, 0.77, None),
        (INF, d12, None),
        (5.267, 1.03, 1.77621),
        (95.318, 0.69, None),
        (2.536, 1.41, 1.73234),  # 15
        (-2.309, 0.28, 1.85504),
        (190.963, 0.3, None),
        (INF, 0.4, 1.51564),
        (INF, 0.5, None),
        (INF, 0.75, 1.51825),  # 20
        (INF, 0.55, 1.61379),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8203798B2/example-5")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
