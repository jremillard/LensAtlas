"""US7019910B2/table-3: microscope objective, 17 elements, 1.3333 mm, NA 0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 1  # not given here
EPD = 2.3981

ROWS = [  # radius, thickness, index
    (17.768, 1.2, 1.508551),  # 1
    (-4.619, 0.05, None),
    (-5.143, 1.0, 1.468033),
    (3.303, 3.8, None),
    (-5.454, 3.1, 1.508551),  # 5
    (8.159, 1.21, None),
    (-48.002, 4.1, 1.468033),
    (-6.303, 0.1, None),
    (-50.602, 1.5, 1.508551),
    (8.036, 0.036, None),  # 10
    (8.036, 4.53, 1.468033),
    (-5.951, 0.1, None),
    (-5.869, 1.5, 1.508551),
    (-18.125, 0.1, None),
    (12.253, 3.35, 1.468033),  # 15
    (-10.0, 0.6, None),
    (-7.503, 1.5, 1.508551),
    (10.832, 0.035, None),
    (10.832, 4.18, 1.468033),
    (-8.472, 0.038, None),  # 20
    (-8.471, 1.5, 1.508551),
    (12.997, 0.2, None),
    (14.109, 4.15, 1.468033),
    (-9.42, 0.5, None),
    (7.481, 3.7, 1.468033),  # 25
    (-16.801, 0.031, None),
    (-16.8, 1.2, 1.508551),
    (3.881, 0.08, None),
    (3.904, 2.4, 1.468033),
    (25.318, 0.1, None),  # 30
    (2.877, 1.88, 1.468033),
    (4.485, 0.2, None),
    (1.302, 1.22, 1.508551),
    (1.302, 0.364, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US7019910B2/table-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """From the last surface before the image plane."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {}
out["f"] = value(lens.paraxial.f2())
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
