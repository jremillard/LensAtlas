"""US6822805B2/data-2: microscope objective, 18 elements, 1.8 mm, NA 0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 1  # not given here
EPD = 3.2393

ROWS = [  # radius, thickness, index
    (2.499, 2.69, 1.508551),  # 1
    (2.331, 0.7, None),
    (-2.524, 0.66, 1.508551),
    (2.802, 5.61, None),
    (-426.779, 2.17, 1.468033),  # 5
    (-4.065, 0.58, None),
    (-3.202, 1.01, 1.508551),
    (16.068, 0.2, None),
    (17.407, 2.75, 1.468033),
    (-8.11, 0.1, None),  # 10
    (9.505, 3.98, 1.468033),
    (-8.284, 0.5, None),
    (-6.914, 1.0, 1.508551),
    (11.515, 0.1, None),
    (10.956, 4.57, 1.468033),  # 15
    (-8.06, 0.2, None),
    (-7.96, 1.0, 1.508551),
    (14.294, 0.1, None),
    (13.042, 4.14, 1.468033),
    (-10.64, 0.1, None),  # 20
    (32.287, 1.0, 1.508551),
    (6.97, 0.2, None),
    (7.044, 4.39, 1.468033),
    (-10.47, 0.2, None),
    (-9.989, 0.96, 1.508551),  # 25
    (257.297, 0.1, None),
    (11.119, 0.9, 1.508551),
    (4.649, 0.5, None),
    (5.421, 2.58, 1.468033),
    (-43.577, 0.1, None),  # 30
    (6.48, 1.74, 1.468033),
    (12.12, 0.1, None),
    (3.752, 1.83, 1.468033),
    (6.943, 0.1, None),
    (1.909, 1.87, 1.508551),  # 35
    (4.682, 0.27, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US6822805B2/data-2")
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
