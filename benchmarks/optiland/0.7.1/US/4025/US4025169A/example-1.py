"""Camera lens, 11 elements, 1 mm, f/1.34. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius, thickness, index
    (3.31, 0.146, 1.639),  # 1
    (1.67, 0.346, None),
    (40.0, 0.237, 1.673),
    (-4.535, 0.2014, None),
    (1.971, 0.5338, 1.744),  # 5
    (0.7735, 0.8325, None),
    (-0.9192, 0.6126, 1.623),
    (-1.35568, 0.0685, None),
    (4.0, 0.26642, 1.623),
    (-4.0, 0.00638, None),  # 10
    (1.731, 0.25246, 1.658),
    (5.42638, 0.33569, None),
    (2.3605, 0.14605, 1.785),
    (1.183, 0.21823, None),
    (11.5687, 0.09232, 1.805),  # 15
    (1.4258, 0.30382, 1.488),
    (-3.06946, 0.00336, None),
    (1.8595, 0.19465, 1.658),
    (-12.0749, 0.00336, None),
    (4.10615, 0.1628, 1.623),  # 20
    (-47.4162, 1.4095, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4025169A/example-1")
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
