"""Camera lens, 10 elements, 55.7 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d11, d22
    1: (INF, 2.0, 11.246, -0.004106),
    2: (1690.36, 3.321, 9.925, -0.003946),
    3: (360.974, 8.82, 4.426, -0.00315),
}


def rows(d8, d11, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (197.353, 5.47, 1.8042),  # 1
        (-131.514, 0.1, None),
        (38.642, 5.13, 1.6968),
        (101.515, 3.76, None),
        (-84.219, 1.7, 1.76182),  # 5
        (25.468, 0.11, None),
        (25.805, 8.73, 1.85135),
        (-102.73, d8, None),
        (185.666, 4.99, 1.84666),
        (-30.289, 1.2, 1.83481),  # 10
        (27.223, d11, None),
        (INF, 3.44, None),
        (-25.977, 4.0, 1.72825),
        (26.385, 5.48, 1.883),
        (-34.444, 1.95, None),  # 15
        (45.552, 4.72, 1.83481),
        (-53.119, 1.13, None),
        (-32.934, 1.4, 1.6398),
        (-71583.423, 19.18, None),
        (INF, 2.8, 1.5168),  # 20
        (INF, 0.5, None),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8873159B2/embodiment-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
