"""US5729385A/embodiment-1: relay lens, 8 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given here
EPD = 9.85
OBJECT_DISTANCE = 197.0

ROWS = [  # radius, thickness, index
    (68.754, 7.73, 1.48749),  # 1
    (-37.568, 3.44, 1.8061),
    (-102.848, 0.697, None),
    (84.31, 6.02, 1.834),
    (-50.71, 3.03, 1.6445),  # 5
    (40.662, 426.734, None),
    (-104.154, 4.2, 1.6134),
    (199.976, 4.0, 1.834),
    (-202.513, 0.5, None),
    (157.532, 4.0, 1.8061),  # 10
    (82.098, 9.78, 1.43875),
    (-134.412, 279.605, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US5729385A/embodiment-1")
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


lens = build(ROWS, EPD, OBJECT_DISTANCE)
out = {}
out["m"] = abs(value(lens.paraxial.magnification()))
out["image"] = paraxial_focus(lens)
print(json.dumps(out))
