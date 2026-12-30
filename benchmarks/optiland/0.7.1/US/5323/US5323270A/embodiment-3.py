"""Camera lens, 10 elements, 294 mm, f/2.9. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d9, d14, d19
    1: (INF, 3.9816, 16.8403, 72.915695),
    2: (2423.7514, 14.8725, 5.9493, 72.917874),
}


def rows(d9, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (156.233, 12.2, 1.49782),  # 1
        (-1806.226, 0.1, None),
        (98.943, 19.3, 1.49782),
        (-385.6, 0.78, None),
        (-403.319, 4.6, 1.7495),  # 5
        (301.384, 39.94, None),
        (83.928, 3.1, 1.76684),
        (45.936, 12.5, 1.4645),
        (220.022, d9, None),
        (161.322, 8.4, 1.6727),  # 10
        (-90.593, 2.3, 1.50137),
        (62.128, 6.31, None),
        (-104.466, 2.3, 1.58267),
        (66.096, d14, None),
        (112.382, 8.2, 1.53172),  # 15
        (-64.652, 2.2, 1.80384),
        (-98.465, 40.4, None),
        (INF, 2.0, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5323270A/embodiment-3")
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
