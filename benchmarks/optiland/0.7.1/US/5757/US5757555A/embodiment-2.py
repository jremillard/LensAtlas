"""Camera lens, 9 elements, 294 mm, f/4.08. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d6, d11
    1: (INF, 28.67945, 11.92087),
    2: (2230.9761, 35.90653, 4.69379),
}


def rows(d6, d11):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (101.7809, 4.0, 1.79631),  # 1
        (76.9969, 11.0, 1.49782),
        (648.8858, 65.6, None),
        (52.3582, 2.9, 1.79631),
        (36.4283, 12.7, 1.49782),  # 5
        (490.6807, d6, None),
        (-169.6578, 2.0, 1.796681),
        (159.2144, 2.0, None),
        (-369.6737, 6.0, 1.80384),
        (-34.8865, 2.0, 1.64),  # 10
        (48.7079, d11, None),
        (INF, 1.5, None),
        (91.502, 5.5, 1.48749),
        (-66.3533, 3.0, 1.79504),
        (-95.3198, 109.391862, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5757555A/embodiment-2")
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
