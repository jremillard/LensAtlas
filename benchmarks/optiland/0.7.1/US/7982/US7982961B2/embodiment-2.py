"""US7982961B2/embodiment-2: microscope objective, 12 elements, 8.99 mm, NA 0.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 17.081

ROWS = [  # radius, thickness, index
    (11.7872, 3.6028, 1.738),  # 1
    (30.8886, 1.0053, 1.618),
    (9.0745, 5.0, None),
    (-17.2984, 1.6702, 1.51633),
    (72.449, 2.0, None),  # 5
    (-121.7083, 4.5611, 1.43875),
    (-10.5534, 2.0, 1.63775),
    (-24.4445, 1.0, None),
    (48.7196, 11.2828, 1.43875),
    (-10.8195, 1.0715, 1.63775),  # 10
    (-27.7141, 0.1266, None),
    (24.9665, 8.2035, 1.43875),
    (-25.2233, 2.0, 1.63775),
    (19.6992, 10.4025, 1.497),
    (-23.756, 0.1, None),  # 15
    (19.5161, 4.1424, 1.56907),
    (104.8848, 0.1, None),
    (8.5877, 11.3905, 1.6779),
    (5.4333, 1.001, None),
    (INF, 0.17, 1.521),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7982961B2/embodiment-2")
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
