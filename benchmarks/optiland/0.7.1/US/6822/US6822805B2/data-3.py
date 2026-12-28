"""US6822805B2/data-3: microscope objective, 18 elements, 1.8 mm, NA 0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 1  # not given here
EPD = 3.2371

ROWS = [  # radius, thickness, index
    (2.496, 2.69, 1.508551),  # 1
    (2.418, 0.82, None),
    (-2.299, 0.66, 1.508551),
    (2.936, 5.51, None),
    (2722.214, 2.17, 1.468033),  # 5
    (-3.96, 0.57, None),
    (-3.118, 1.01, 1.508551),
    (14.995, 0.2, None),
    (16.088, 2.75, 1.468033),
    (-7.926, 0.1, None),  # 10
    (8.475, 3.98, 1.468033),
    (-8.753, 0.47, None),
    (-7.219, 1.0, 1.508551),
    (8.794, 0.2, None),
    (9.061, 4.57, 1.468033),  # 15
    (-7.793, 0.1, None),
    (-7.886, 1.0, 1.508551),
    (12.013, 0.1, None),
    (11.073, 4.14, 1.468033),
    (-11.196, 0.1, None),  # 20
    (45.342, 1.0, 1.508551),
    (6.501, 0.2, None),
    (6.592, 4.39, 1.468033),
    (-9.218, 0.2, None),
    (-8.802, 0.96, 1.508551),  # 25
    (67.692, 0.1, None),
    (8.797, 0.9, 1.508551),
    (4.506, 0.52, None),
    (5.351, 2.58, 1.468033),
    (-69.28, 0.1, None),  # 30
    (6.678, 1.74, 1.468033),
    (17.761, 0.1, None),
    (4.11, 1.83, 1.468033),
    (9.169, 0.1, None),
    (1.817, 1.87, 1.508551),  # 35
    (4.546, 0.27, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US6822805B2/data-3")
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
