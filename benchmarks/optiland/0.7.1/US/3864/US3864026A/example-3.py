"""Camera lens, 13 elements, 1 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 21
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (4.713, 0.16, 1.623),  # 1
    (1.794, 0.948, None),
    (22.89, 0.345, 1.623),
    (-18.05, 0.006, None),
    (4.793, 0.13, 1.691),  # 5
    (1.822, 0.545, None),
    (11.46, 0.321, 1.785),
    (-14.25, 0.003, None),
    (2.823, 0.123, 1.713),
    (1.378, 0.462, None),  # 10
    (2.172, 0.922, 1.713),
    (-1.586, 0.215, 1.564),
    (-3.06, 0.003, None),
    (1.675, 0.051, 1.788),
    (0.504, 0.227, None),  # 15
    (1.696, 0.379, 1.785),
    (-7.29, 0.056, None),
    (INF, 0.052, 1.522),
    (INF, 0.054, None),
    (-8.173, 0.184, 1.465),  # 20
    (-0.707, 0.112, None),
    (-1.383, 0.513, 1.785),
    (2.378, 0.072, None),
    (-2.685, 0.158, 1.465),
    (-0.835, 0.004, None),  # 25
    (22.61, 0.178, 1.465),
    (-1.303, 2.351, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3864026A/example-3")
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
