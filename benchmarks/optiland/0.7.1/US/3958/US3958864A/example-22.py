"""Camera lens, 9 elements, 1 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.65457, 0.062195, 1.63408),  # 1
    (0.67164, 0.403965, None),
    (-3.40474, 0.30344, 1.66735),
    (-1.85987, 0.055437, None),
    (1.33577, 0.039787, 1.47624),  # 5
    (0.49478, 0.227711, None),
    (0.85798, 0.079477, 1.74265),
    (3.45524, 0.14773, None),
    (1.65951, 0.240255, 1.67291),
    (-1.00365, 0.106584, None),  # 10
    (-0.81464, 0.087768, 1.46415),
    (1.17984, 0.053185, None),
    (-1.89577, 0.036428, 1.80292),
    (0.8152, 0.130001, 1.47489),
    (-0.67026, 0.002175, None),  # 15
    (-16.32765, 0.07437, 1.74334),
    (-1.19479, 1.3529, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3958864A/example-22")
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
