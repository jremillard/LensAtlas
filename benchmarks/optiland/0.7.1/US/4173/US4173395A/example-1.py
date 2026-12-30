"""Wide-angle lens, 9 elements, 100 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (207.46, 5.36, 1.51633),  # 1
    (76.973, 25.89, None),
    (168.06, 9.82, 1.58913),
    (-656.53, 0.18, None),
    (57.78, 5.71, 1.51633),  # 5
    (34.36, 17.86, None),
    (-234.66, 38.39, 1.51112),
    (-654.36, 0.36, None),
    (119.4, 10.71, 1.834),
    (-302.61, 8.93, None),  # 10
    (-412.48, 14.71, 1.74077),
    (93.34, 4.11, None),
    (-163.29, 6.07, 1.8044),
    (-74.33, 3.21, None),
    (-146.4, 5.36, 1.64769),  # 15
    (89.19, 10.71, 1.6968),
    (-71.99, 134.71, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4173395A/example-1")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
