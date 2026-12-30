"""Endoscope objective, 6 elements, 1.416 to 1.425 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.071  # no value depends on it

POSITIONS = {  # object distance, d2, d11
    1: (60.0, 0.40331, 0.22167),
    2: (30.0, 0.35779, 0.26718),
}


def rows(d2, d11):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (INF, 0.3, 1.77066),  # 1
        (INF, d2, None),
        (5.3167, 0.3, 1.65222),
        (0.7611, 0.43, None),
        (-7.7094, 0.4, 1.97189),  # 5
        (-3.0652, 0.5227, None),
        (INF, 0.0, None),
        (INF, 0.4, 1.523),
        (INF, 0.03, None),
        (-24.9434, 0.35, 1.88815),  # 10
        (-1.5629, d11, None),
        (-6.8273, 1.1754, 1.65425),
        (-1.0062, 0.4, 1.93429),
        (-2.49, 0.08, None),
        (5.9471, 0.6, 1.59143),  # 15
        (INF, 0.8, 1.51825),
        (INF, 1.3, 1.51825),
        (INF, 0.02, 1.5119),
        (INF, 0.4, 1.6135),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12342984B2/example-5")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))
