"""Camera lens, 8 elements, 148.5 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d11
    1: (INF, 9.81, 20.81),
    2: (6022.2, 12.27, 18.35),
    3: (1201.0, 23.47, 7.15),
}


def rows(d8, d11):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (162.221, 5.74, 1.62041),  # 1
        (2466.331, 0.2, None),
        (61.201, 8.19, 1.618),
        (192.485, 0.2, None),
        (39.808, 8.99, 1.618),  # 5
        (137.613, 0.3, None),
        (158.446, 3.45, 1.64769),
        (29.868, d8, None),
        (1802.167, 2.38, 1.80518),
        (-459.541, 3.0, 1.55149),  # 10
        (51.492, d11, None),
        (-73.805, 7.0, 1.48749),
        (-59.292, 16.08, None),
        (73.208, 5.0, 1.48749),
        (603.553, 67.676634, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6317275B1/embodiment-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
