"""Camera lens, 8 elements, 392 mm, f/5.6. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d6, d10
    1: (INF, 76.26197, 26.4219),
    2: (3620.4208, 97.50104, 5.18283),
}


def rows(d6, d10):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (174.8065, 4.0, 1.79631),  # 1
        (130.7975, 8.0, 1.49782),
        (-1326.9075, 65.6, None),
        (68.3567, 2.9, 1.796681),
        (49.2108, 8.0, 1.49782),  # 5
        (105.2777, d6, None),
        (-81.8722, 4.0, 1.69911),
        (-63.2821, 8.6, None),
        (-67.0852, 3.0, 1.4645),
        (95.7616, d10, None),  # 10
        (INF, 2.0, None),
        (235.1209, 5.0, 1.518601),
        (-62.7891, 3.9, 1.772789),
        (-96.5075, 161.593096, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5757555A/embodiment-4")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
