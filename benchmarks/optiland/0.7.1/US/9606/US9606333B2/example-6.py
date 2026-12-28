"""US9606333B2/example-6: microscope relay lens, 8 elements, NA 0.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 10.55
OBJECT_DISTANCE = 65.89

ROWS = [  # radius, thickness, index
    (-65.5127, 15.0, 1.45852),  # 1
    (-33.3857, 33.5, None),
    (-19.3051, 16.67, 1.8061),
    (-39.3033, 0.5, None),
    (-1044.0235, 12.33, 1.6134),  # 5
    (67.8995, 8.64, 1.43875),
    (-34.8335, 179.11, None),
    (INF, -109.1, None),
    (59.2425, 8.05, 1.43875),
    (-53.3221, 6.0, 1.6134),  # 10
    (-171.9572, 1.03, None),
    (39.9633, 10.03, 1.7859),
    (INF, 6.02, 1.741),
    (26.3873, 109.27, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US9606333B2/example-6")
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
