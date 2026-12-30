"""Lens with several focus positions, 9 elements, 87.65 to 86.75 mm, f/2.9. Optiland 0.7.1.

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

POSITIONS = {  # d14, d16, d18
    1: (17.53, 1.85, 38.972854),
    2: (3.91, 3.61, 50.832171),
}


def rows(d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (47.893, 4.62, 1.6968),  # 1
        (110.989, 0.07, None),
        (36.603, 4.35, 1.5924),
        (58.274, 3.0, None),
        (86.662, 1.67, 1.59551),  # 5
        (28.765, 11.82, None),
        (35.853, 3.1, 1.618),
        (167.053, 3.06, None),
        (-51.623, 3.0, 1.6398),
        (37.308, 2.57, None),  # 10
        (186.745, 1.2, 1.80518),
        (61.78, 0.23, None),
        (47.808, 5.73, 1.834),
        (-46.245, d14, None),
        (-41.659, 3.5, 1.8061),  # 15
        (-25.136, d16, None),
        (-22.662, 1.19, 1.60717),
        (-60.021, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6552857B2/embodiment-13")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
