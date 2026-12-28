"""US6069744A/example-1: microscope objective, 17 elements, 1.8 mm, NA 0.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.98

ROWS = [  # radius, thickness, index
    (-6.1791, 0.7, 1.48749),  # 1
    (9.9448, 1.7, 1.78472),
    (-6.383, 0.9, None),
    (-5.1252, 0.7, 1.51633),
    (4.2773, 3.5361, None),  # 5
    (-113.1551, 0.7, 1.51633),
    (11.1868, 4.1064, None),
    (-5.2801, 1.0, 1.883),
    (75.0219, 3.5, 1.78472),
    (-6.2021, 0.45, None),  # 10
    (-56.6577, 1.05, 1.72047),
    (9.9876, 6.3, 1.43875),
    (-6.7174, 1.45, 1.74),
    (INF, 0.5998, None),
    (40.5665, 4.5, 1.497),  # 15
    (-14.2789, 0.1992, None),
    (-66.5977, 1.9, 1.65412),
    (22.0208, 5.2, 1.43875),
    (-23.3616, 0.1998, None),
    (26.8974, 7.25, 1.43875),  # 20
    (-16.3184, 2.5, 1.6134),
    (24.2497, 7.6, 1.43875),
    (-25.9655, 0.1925, None),
    (40.3819, 2.9, 1.883),
    (INF, 0.2, None),  # 25
    (15.8686, 3.75, 1.883),
    (32.7306, 15.65, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US6069744A/example-1")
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
