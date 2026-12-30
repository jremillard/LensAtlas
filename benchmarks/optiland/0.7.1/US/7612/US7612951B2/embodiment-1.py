"""Zoom projection lens, 16 elements, 52.65 to 85.36 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d18, d37
    1: (9.931, 38.537, 5.869, 0.5257043),
    2: (25.285, 19.534, 9.519, 0.5450335),
    3: (43.295, 5.943, 5.099, 0.5228976),
}


def rows(d6, d12, d18, d37):
    """Surfaces 1 to 37: radius, thickness, index."""
    return [
        (206.516, 5.0, 1.672),  # 1
        (89.927, 1.988, None),
        (88.934, 19.417, 1.5168),
        (-748.055, 0.6, None),
        (128.484, 9.934, 1.5168),  # 5
        (583.546, d6, None),
        (109.884, 4.0, 1.497),
        (39.745, 12.459, None),
        (-120.635, 2.5, 1.497),
        (50.99, 7.436, None),  # 10
        (54.127, 5.652, 1.6727),
        (118.936, d12, None),
        (-42.049, 3.0, 1.497),
        (-90.6, 5.77, None),
        (-57.949, 3.0, 1.67003),  # 15
        (1373.702, 6.891, None),
        (-686.398, 8.125, 1.6968),
        (-54.236, d18, None),
        (INF, 20.0, None),
        (105.309, 5.213, 1.67003),  # 20
        (1469.27, 5.0, None),
        (95.02, 2.0, 1.713),
        (47.282, 3.259, None),
        (62.656, 7.618, 1.497),
        (-762.282, 40.648, None),  # 25
        (101.752, 10.671, 1.497),
        (-68.34, 2.579, None),
        (-128.128, 5.0, 1.8061),
        (58.492, 10.0, None),
        (82.682, 11.708, 1.497),  # 30
        (-151.641, 3.725, None),
        (96.325, 9.702, 1.497),
        (-525.945, 15.3, None),
        (INF, 85.0, 1.5168),
        (INF, 5.0, None),  # 35
        (INF, 3.0, 1.50847),
        (INF, d37, None),  # 37
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US7612951B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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


out = {}
table = rows(*POSITIONS[1])
out["f_32_33"] = focal_length(build(table[31:33]))
print(json.dumps(out))
