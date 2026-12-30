"""Telephoto lens, 12 elements, 195 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d9, d14, d21
    1: (INF, 19.0, 14.9728, 58.783343),
    2: (1683.5, 29.097, 4.8758, 58.827743),
}


def rows(d9, d14, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (106.026, 18.0, 1.49782),  # 1
        (-4696.044, 0.3, None),
        (87.036, 22.0, 1.49782),
        (-431.253, 4.0, 1.6968),
        (201.047, 1.0, None),  # 5
        (73.272, 11.0, 1.49782),
        (172.53, 3.0, 1.78797),
        (39.02, 18.5, 1.49782),
        (426.343, d9, None),
        (-200.0, 3.0, 1.48749),  # 10
        (56.795, 5.2, None),
        (-280.501, 8.0, 1.80384),
        (-36.564, 3.0, 1.64),
        (49.573, d14, None),
        (INF, 1.2, None),  # 15
        (105.103, 5.0, 1.7481),
        (-85.683, 2.5, None),
        (-40.904, 3.0, 1.80518),
        (-92.849, 7.0, None),
        (-316.419, 5.0, 1.64),  # 20
        (-48.897, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7411745B2/example-2")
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
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
