"""US7982961B2/embodiment-1: microscope objective, 14 elements, 8.99 mm, NA 0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 16.182

ROWS = [  # radius, thickness, index
    (13.0968, 4.4853, 1.72342),  # 1
    (-101.1055, 1.0, 1.618),
    (9.5671, 5.0, None),
    (-11.8879, 3.6893, 1.673),
    (-48.103, 5.071, 1.43875),  # 5
    (-43.4784, 1.0, None),
    (45.9999, 4.0205, 1.43875),
    (-34.826, 2.0, 1.63775),
    (-26.1185, 1.0, None),
    (-69.0762, 5.7901, 1.43875),  # 10
    (-11.79, 1.2435, 1.63775),
    (-38.3576, 0.1, None),
    (16.7512, 7.1229, 1.43875),
    (-35.3625, 2.0, 1.63775),
    (12.2819, 6.17, 1.497),  # 15
    (-357.0144, 0.1, None),
    (19.4119, 2.8626, 1.56907),
    (133.0183, 0.1, None),
    (9.7426, 4.0131, 1.56907),
    (14.85, 0.0447, None),  # 20
    (8.4262, 7.6651, 1.883),
    (5.4934, 1.0275, None),
    (INF, 0.17, 1.521),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7982961B2/embodiment-1")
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
