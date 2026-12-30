"""Camera lens, 8 elements, 31 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (12.896, 4.87, 1.744),  # 1
    (33.58, 1.05, None),
    (-71.215, 1.35, 1.7618),
    (13.303, 1.87, None),
    (34.441, 2.8, 1.834),  # 5
    (-18.337, 0.46, None),
    (-17.438, 1.44, 1.72342),
    (-50.004, 0.5, None),
    (45.196, 1.3, 1.8061),
    (-76.788, 0.52, None),  # 10
    (-16.923, 0.9, 1.5934),
    (84.374, 0.24, None),
    (-2804.47, 2.0, 1.7725),
    (-18.142, 0.1, None),
    (39.302, 1.0, 1.5934),  # 15
    (20.357, 20.028894, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4634235A/embodiment-4-with-auxiliary-lens")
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
