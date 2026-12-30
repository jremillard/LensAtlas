"""Immersion microscope objective for many liquids, 18 mm, NA 0.3, embodiment 2, liquid with index 1.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.9  # no value depends on it

ROWS = [  # radius, thickness, index
    (51.761732, 4.0, 1.6134),  # 1
    (152.716104, 0.2, None),
    (12.969019, 5.5, 1.51633),
    (10.534908, 13.702075, None),
    (-17.673147, 3.0, 1.43384),  # 5
    (9.856353, 14.556918, None),
    (77.457188, 6.0, 1.43384),
    (-14.99262, 0.2, None),
    (106.801765, 6.0, 1.43384),
    (-12.962794, 2.0, 1.51633),  # 10
    (20.533237, 6.0, 1.43384),
    (-44.996166, 0.2, None),
    (29.919704, 6.0, 1.43384),
    (-20.225265, 2.0, 1.51633),
    (-104.020825, 0.2, None),  # 15
    (46.318669, 4.0, 1.72916),
    (-402.597992, 0.5, None),
    (INF, 8.738823, 1.43875),
    (INF, 20.102235, 1.54),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11808933B2/embodiment-2-liquid-2-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
