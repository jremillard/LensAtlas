"""US9606333B2/example-7: microscope relay lens, 8 elements, NA 0.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 12.97
OBJECT_DISTANCE = 81

ROWS = [  # radius, thickness, index
    (-797.8562, 7.59, 1.45852),  # 1
    (-69.2105, 77.0, None),
    (-42.8875, 15.48, 1.8061),
    (-61.0692, 0.5, None),
    (470.0948, 9.91, 1.65412),  # 5
    (94.8706, 7.96, 1.43875),
    (-69.7167, 82.19, None),
    (INF, -12.19, None),
    (38.3528, 10.0, 1.43875),
    (-55.3767, 10.54, 1.6134),  # 10
    (-365.8312, 0.1, None),
    (32.6608, 5.0, 1.7859),
    (INF, 1.92, 1.741),
    (22.5964, 116.48, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US9606333B2/example-7")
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
