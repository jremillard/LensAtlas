"""Camera lens, 10 elements, 1 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (1.8, 0.06825, 1.713),  # 1
    (1.47, 0.052, None),
    (1.8, 0.0648, 1.62),
    (0.8, 0.402, None),
    (-2.7735, 0.5646, 1.639),  # 5
    (-1.6863, 0.0036, None),
    (0.8416, 0.06477, 1.744),
    (0.6246, 0.31046, None),
    (0.9279, 0.31654, 1.744),
    (-0.6246, 0.112, 1.67),  # 10
    (1.8, 0.1095, None),
    (3.1404, 0.1855, 1.702),
    (-1.8, 0.1255, None),
    (-0.8416, 0.06488, 1.848),
    (1.8, 0.062, None),  # 15
    (-2.7735, 0.1065, 1.713),
    (-0.8473, 0.0266, None),
    (INF, 0.16136, 1.788),
    (-1.16581, 1.2591, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3958864A/example-10")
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
