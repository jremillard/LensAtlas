"""Endoscope objective, 7 elements, f/3.59. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.033  # no value depends on it

POSITIONS = {  # object distance, d7, d9
    1: (19.6, 0.8886, 2.35204),
    2: (2.94, 2.68265, 0.55799),
}


def rows(d7, d9):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (INF, 0.392, 1.88815),  # 1
        (1.1978, 0.7258, None),
        (INF, 0.539, 1.51965),
        (INF, 0.0916, None),
        (-8.5445, 0.3562, 1.82017),  # 5
        (2.0068, 0.6236, 1.93429),
        (9.6984, d7, None),
        (1.7412, 0.4266, 1.85504),
        (1.6907, d9, None),
        (INF, 0.0434, None),  # 10
        (4.8299, 1.21, 1.57392),
        (-1.1335, 0.2744, 2.01169),
        (-2.2552, 0.049, None),
        (14.3813, 0.5466, 1.48915),
        (-2.5615, 0.5929, None),  # 15
        (INF, 4.508, 1.73234),
        (INF, 0.784, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9766437B2/example-3")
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
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))
