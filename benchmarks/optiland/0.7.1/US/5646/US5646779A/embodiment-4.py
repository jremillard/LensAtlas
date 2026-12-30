"""Camera lens, 13 elements, 276.48 to 293.88 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11, d16, d26
    1: (INF, 28.0386, 19.6015, 72.995),
    2: (2200.365, 39.02, 8.6201, 72.995),
}


def rows(d11, d16, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (INF, 4.0, 1.5168),  # 1
        (INF, 0.6, None),
        (148.775, 11.0, 1.49782),
        (1291.7928, 0.3, None),
        (142.0522, 15.0, 1.49782),  # 5
        (-376.6713, 6.0, None),
        (-318.971, 5.0, 1.79631),
        (755.2599, 38.0, None),
        (100.0747, 3.5, 1.77279),
        (53.625, 16.0, 1.49782),  # 10
        (-1263.6268, d11, None),
        (-175.4746, 2.7, 1.58913),
        (80.9192, 4.2, None),
        (-173.2581, 7.0, 1.72342),
        (-42.2, 2.8, 1.5168),  # 15
        (73.7941, d16, None),
        (INF, 2.0, None),
        (191.0046, 5.8, 1.5186),
        (-86.5325, 3.1, None),
        (-42.7962, 4.0, 1.80384),  # 20
        (-63.3964, 7.1, None),
        (-163.9633, 6.7, 1.4645),
        (-51.3067, 6.5, None),
        (INF, 25.7, None),
        (INF, 2.0, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5646779A/embodiment-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))
