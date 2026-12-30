"""Endoscope objective that also works as a magnifier, example 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d5, d7, d8, d10
    1: (10.4774, 0.7137, 0.2009, 0.1233, 0.5576),
    2: (1.4871, 0.0663, 0.8483, 0.4532, 0.2276),
}


def rows(d5, d7, d8, d10):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (INF, 0.2704, 1.883),  # 1
        (0.7039, 0.4557, None),
        (INF, 0.2366, 1.7847),
        (1.4303, 0.6827, 1.6204),
        (-1.7002, d5, None),  # 5
        (2.1876, 0.5408, 1.5891),
        (-1.6275, d7, None),
        (INF, d8, None),
        (-9.6848, 0.2366, 1.755),
        (1.0736, d10, None),  # 10
        (1.4196, 0.676, 1.5163),
        (-12.5825, 0.2102, None),
        (1.5114, 1.1356, 1.4875),
        (-0.9768, 0.2366, 1.8467),
        (-3.2433, 1.3135, None),  # 15
        (INF, 0.2028, 1.5163),
        (INF, 0.0, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6353504B1/example-3")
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
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
out["image_2"] = focus(lens)
print(json.dumps(out))
