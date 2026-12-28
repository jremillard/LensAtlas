"""US9069182B2/embodiment-1: microscope tube lens, 6 elements, 180 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 22.5003

ROWS = [  # radius, thickness, index
    (INF, 162.0, None),  # 1
    (40.155, 9.67, 1.497),
    (-328.499, 1.0, None),
    (88.849, 8.63, 1.48749),
    (-51.485, 8.02, 1.51633),  # 5
    (31.708, 13.631, None),
    (-29.997, 4.3, 1.65412),
    (-70.859, 35.335, None),
    (98.904, 7.2, 1.741),
    (-109.832, 2.084, None),  # 10
    (-57.015, 5.9, 1.72151),
    (-91.13, 109.232, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US9069182B2/embodiment-1")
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
