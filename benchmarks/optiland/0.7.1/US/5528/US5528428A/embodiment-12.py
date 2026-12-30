"""Camera lens, 7 elements, 28.9 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d13
    1: (INF, 2.6, 20.839382),
    2: (249.88, 2.427, 24.391555),
}


def rows(d5, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (17.1, 1.5, 1.54739),  # 1
        (9.2824, 2.7, None),
        (12.9097, 3.9, 1.84042),
        (-60.1829, 1.1, 1.62588),
        (14.6504, d5, None),  # 5
        (INF, 2.4, None),
        (50.3, 3.3, 1.79668),
        (-10.6591, 1.0, 1.6727),
        (43.956, 1.4, None),
        (-36.8415, 3.0, 1.79668),  # 10
        (-13.0249, 1.5, None),
        (-9.8051, 1.5, 1.58144),
        (-14.8205, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5528428A/embodiment-12")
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
out["bf_1"] = focus(lens)
print(json.dumps(out))
