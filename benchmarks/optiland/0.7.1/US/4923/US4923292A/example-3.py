"""Camera lens, 8 elements, 49.98 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11, d15
    1: (INF, 0.75, 40.042976),
    2: (53.754178, 14.25, 68.745327),
}


def rows(d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (64.29, 1.5, 1.61405),  # 1
        (26.77, 11.59, None),
        (26.134, 6.01, 1.60311),
        (1322.823, 6.82, None),
        (16.253, 3.8, 1.80518),  # 5
        (12.801, 11.89, None),
        (-12.939, 1.2, 1.69895),
        (114.481, 4.7, 1.6968),
        (-17.651, 0.05, None),
        (77.782, 2.97, 1.8061),  # 10
        (-51.908, d11, None),
        (406.012, 1.3, 1.6935),
        (38.351, 2.72, None),
        (152.956, 2.84, 1.60323),
        (-73.724, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4923292A/example-3")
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
out["m_2"] = magnification(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
