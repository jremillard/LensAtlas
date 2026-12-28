"""US9606333B2/example-5: microscope relay lens, 9 elements, NA 0.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 15.64
OBJECT_DISTANCE = 97.83

ROWS = [  # radius, thickness, index
    (91.6079, 3.0, 1.43875),  # 1
    (-86.2899, 74.37, None),
    (-18.0627, 16.48, 1.8061),
    (-28.7029, 0.5, None),
    (-310.1102, 3.61, 1.6134),  # 5
    (48.8016, 6.82, 1.43875),
    (-32.1831, 4.37, None),
    (-42.7554, 12.89, 1.51633),
    (-76.1126, 25.09, None),
    (INF, 32.91, None),  # 10
    (72.7056, 8.0, 1.43875),
    (-56.1412, 0.01, None),
    (-55.7831, 6.0, 1.6134),
    (-176.4717, 1.0, None),
    (45.527, 10.0, 1.7859),  # 15
    (INF, 6.0, 1.741),
    (33.8668, 116.58, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US9606333B2/example-5")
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
