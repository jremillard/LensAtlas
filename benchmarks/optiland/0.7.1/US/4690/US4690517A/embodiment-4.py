"""Wide-angle lens, 12 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (196.079, 24.51, 1.6228),  # 1
    (509.128, 0.49, None),
    (135.784, 5.882, 1.78472),
    (54.412, 18.137, None),
    (94.921, 5.882, 1.713),  # 5
    (50.735, 18.137, None),
    (357.843, 15.686, 1.74),
    (-117.647, 6.863, 1.76684),
    (54.902, 24.51, 1.64831),
    (4411.767, 0.49, None),  # 10
    (160.784, 16.176, 1.68893),
    (-441.177, 7.353, None),
    (-418.058, 16.176, 1.62041),
    (-82.787, 13.235, None),
    (-111.765, 23.039, 1.77279),  # 15
    (-79.902, 6.863, 1.78472),
    (256.373, 3.922, None),
    (-367.647, 10.784, 1.62041),
    (-84.101, 0.49, None),
    (563.726, 13.725, 1.62041),  # 20
    (-149.932, 185.468024, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4690517A/embodiment-4")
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
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
