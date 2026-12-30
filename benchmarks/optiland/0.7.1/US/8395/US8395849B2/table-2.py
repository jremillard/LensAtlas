"""Camera lens, 9 elements, 40 mm, f/3.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d14
    1: (INF, 0.9999, 1.0),
    2: (79.767, 3.2879, 14.1),
    3: (37.887, 5.3436, 26.153),
}


def rows(d4, d14):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-106.8278, 1.85, 1.744),  # 1
        (25.6391, 1.0, None),
        (95.5375, 2.6, 1.78472),
        (-127.7017, d4, None),
        (48.2706, 6.1, 1.7725),  # 5
        (-21.3213, 1.5, 1.54814),
        (-73.4809, 2.5, None),
        (INF, 7.96, None),
        (-12.2937, 1.4, 1.74077),
        (6776.3938, 1.4, None),  # 10
        (-33.3157, 3.0, 1.6516),
        (-14.865, 0.24, None),
        (158762.6337, 3.5, 1.741),
        (-21.9061, d14, None),
        (73.6737, 1.6, 1.71999),  # 15
        (36.6378, 3.2, None),
        (-95.7156, 3.0, 1.60342),
        (-46.6605, 40.138022, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8395849B2/table-2")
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
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
