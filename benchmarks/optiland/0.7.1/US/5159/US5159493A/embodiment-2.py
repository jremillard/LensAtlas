"""Camera lens, 18 elements, 9.7 mm, f/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 18
EPD = 0.49  # no value depends on it

POSITIONS = {  # object distance, d8, d15, d35
    1: (INF, 3.26, 66.8, 16.0),
    2: (450.0, 7.16, 62.28, 16.62),
}


def rows(d8, d15, d35):
    """Surfaces 1 to 35: radius, thickness, index."""
    return [
        (139.909, 3.5, 1.7762),  # 1
        (67.342, 14.5, None),
        (195.911, 12.2, 1.51825),
        (-315.719, 0.2, None),
        (92.159, 2.4, 1.88814),  # 5
        (43.992, 8.7, None),
        (101.956, 2.3, 1.82548),
        (61.819, d8, None),
        (45.618, 12.0, 1.63509),
        (-314.075, 0.3, None),  # 10
        (83.874, 2.1, 1.88814),
        (29.637, 6.5, None),
        (104.71, 10.5, 1.81264),
        (-36.407, 2.1, 1.88814),
        (63.906, d15, None),  # 15
        (-1305.9, 2.0, 1.72309),
        (26.669, 11.0, 1.7231),
        (-244.808, 15.6, None),
        (-34.922, 5.7, 1.88814),
        (-934.482, 0.8, None),  # 20
        (461.757, 9.5, 1.49845),
        (-46.269, 0.2, None),
        (-820.558, 8.8, 1.49845),
        (-67.528, 0.2, None),
        (7538.9, 2.2, 1.85649),  # 25
        (88.227, 11.0, 1.48915),
        (-88.224, 0.2, None),
        (114.166, 2.3, 1.85649),
        (56.804, 11.8, 1.48915),
        (-145.041, 0.2, None),  # 30
        (62.986, 10.7, 1.71615),
        (-518.147, 2.0, None),
        (INF, 50.5, 1.69979),
        (INF, 18.5, 1.51872),
        (INF, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5159493A/embodiment-2")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
# From surface 32, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[31:-1])
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))
