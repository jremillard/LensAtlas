"""Camera lens, 12 elements, 283.42 to 293.99 mm, f/2.9. Optiland 0.7.1.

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

POSITIONS = {  # object distance, d9, d14, d24
    1: (INF, 25.9474, 22.08, 83.631),
    2: (2208.764, 42.4151, 5.6123, 83.631),
}


def rows(d9, d14, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (113.0615, 15.0, 1.49782),  # 1
        (-4171.0168, 1.14, None),
        (143.5217, 14.0, 1.435),
        (-1026.4512, 8.566, None),
        (-470.7706, 5.899, 1.7495),  # 5
        (385.2294, 29.084, None),
        (85.534, 2.761, 1.6516),
        (40.4354, 15.0, 1.49782),
        (139.9153, d9, None),
        (-551.4153, 7.0, 1.72342),  # 10
        (-62.9412, 2.243, 1.5186),
        (111.4623, 5.0, None),
        (-110.3623, 2.243, 1.53996),
        (71.9391, d14, None),
        (INF, 3.0, None),  # 15
        (407.5412, 6.2, 1.49782),
        (-89.3797, 3.5, None),
        (-39.8769, 5.8, 1.80411),
        (-56.4673, 5.042, None),
        (-766.2726, 6.0, 1.49782),  # 20
        (-58.0553, 15.2, None),
        (INF, 4.9, None),
        (INF, 2.0, 1.5168),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5646779A/embodiment-6")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))
