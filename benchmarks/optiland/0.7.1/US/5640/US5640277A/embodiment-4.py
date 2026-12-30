"""Camera lens, 9 elements, 85 mm, f/1.43. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d6, d16
    1: (INF, 17.7998, 1.0995),
    2: (836.06, 6.9879, 11.9115),
}


def rows(d6, d16):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (56.1186, 11.0, 1.603),  # 1
        (373.2313, 0.1, None),
        (41.403, 8.1, 1.80411),
        (68.827, 4.65, None),
        (102.4853, 2.4, 1.71736),  # 5
        (28.4811, d6, None),
        (43.8059, 4.7, 1.79631),
        (219.1563, 2.45, None),
        (-95.3469, 1.8, 1.64831),
        (41.2488, 4.2, None),  # 10
        (INF, 3.6, None),
        (-47.7389, 1.9, 1.6727),
        (75.2626, 9.1, 1.86994),
        (-55.7112, 0.1, None),
        (92.9367, 4.0, 1.78797),  # 15
        (-180.9529, d16, None),
        (-299.1767, 2.0, 1.77279),
        (-226.3008, 38.1197, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5640277A/embodiment-4")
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
