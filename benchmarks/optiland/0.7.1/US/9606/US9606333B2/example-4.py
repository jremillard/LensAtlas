"""US9606333B2/example-4: microscope relay lens, 8 elements, NA 0.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 5.207
OBJECT_DISTANCE = 32.55

ROWS = [  # radius, thickness, index
    (-42.7747, 4.1, 1.51633),  # 1
    (-26.9698, 86.46, None),
    (-20.8613, 14.15, 1.67003),
    (-34.3909, 0.1, None),
    (-1261.8995, 15.54, 1.65412),  # 5
    (69.053, 11.93, 1.43875),
    (-38.1823, 54.58, None),
    (INF, 15.42, None),
    (72.7056, 8.0, 1.43875),
    (-56.1412, 0.0, None),  # 10
    (-55.7831, 6.0, 1.6134),
    (-176.4717, 1.0, None),
    (45.527, 10.0, 1.7859),
    (INF, 6.0, 1.741),
    (33.8668, 116.5, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US9606333B2/example-4")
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


lens = build(ROWS, OBJECT_DISTANCE)
out = {}
out["m"] = abs(value(lens.paraxial.magnification()))
out["image"] = paraxial_focus(lens)
print(json.dumps(out))
