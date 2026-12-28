"""US12710633B2/example-3: microscope objective, 15 elements, 16.67 mm, NA 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 33.34

ROWS = [  # radius, thickness, index
    (24.699, 8.2, 1.883),  # 1
    (-434.518, 1.29, 1.734),
    (17.007, 12.0, None),
    (-21.128, 1.2, 1.7292),
    (66.192, 6.8, 1.4978),  # 5
    (-34.455, 0.15, None),
    (69.507, 1.2, 1.816),
    (34.217, 10.0, 1.4343),
    (-44.923, 0.3, None),
    (34.377, 9.0, 1.4978),  # 10
    (-132.395, 0.15, None),
    (50.11, 8.0, 1.4339),
    (-63.797, 1.8, 1.7432),
    (20.736, 9.2, 1.4978),
    (-125.876, 0.15, None),  # 15
    (26.675, 7.8, 1.4339),
    (-49.191, 1.5, 1.6935),
    (-100.0, 0.15, None),
    (13.857, 5.2, 1.5924),
    (37.602, 0.15, None),  # 20
    (11.493, 6.5, 1.883),
    (3.501, 2.0, 1.4585),
    (INF, 2.3, 1.33),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12710633B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """From the last surface before the image plane."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
